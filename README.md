# Spotag
Tag your songs with Spotify metadata


# Supported Files

- ✅ m4a 
- 🟩 mp3 
- 🟩 flac


# Dev
```
export DEV=1
```

# Configure
> NOTE: If you have configured **spotdl** with `client_id` and `client_secret`, spotag will use them.

**spotag** needs `client_id` and `client_secret` from spotify. Get yours [here](https://developer.spotify.com/dashboard)

put 'em here

`~/.spotag/config.json`

`C:\Users\<User>\.spotag\config.json`

like this
```json
{
    "client_id": "<YOUR ID>",
    "client_secret": "<YOUR SECRET>"
}
```

