from pathlib import Path
from typing import List

import mutagen.mp4 as mp4

from spotag import log
from spotag.spotify import Album, Artist, Track


def set_meta(
    file: Path, track: Track, artists: List[Artist] | None = None, album: Album | None = None
):
    m = mp4.MP4(file)

    m["©nam"] = track.name
    log.info(f"track name: {track.name}")

    m["©ART"] = track.artists
    log.info(f"track artists: {track.artists}")

    m["aART"] = track.album_artist
    log.info(f"track album artist: {track.album_artist}")

    m["©alb"] = track.album_name
    log.info(f"track album name: {track.album_name}")

    m["©day"] = track.year
    log.info(f"track year: {track.year}")

    m["trkn"] = [(track.track_number, track.tracks_count)]
    log.info(f"track number: {track.track_number}/{track.tracks_count}")

    m["©cmt"] = ""  # TODO
    m["covr"] = [mp4.MP4Cover(data=track.cover, imageformat=mp4.MP4Cover.FORMAT_JPEG)]

    genres = []
    if album:
        genres = album.genres
    if artists:
        for artist in artists:
            genres += artist.genres
    genres = [str(g).title() for g in genres]

    log.info(f"genres: {genres}")
    m["©gen"] = genres

    m["rtng"] = (4 if track.explicit else 2,)
    m["----:spotag:id"] = str(track.id).encode("utf-8")
    m["----:spotag:popularity"] = str(track.popularity).encode("utf-8")

    m.save()
