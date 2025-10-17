from dataclasses import asdict, dataclass


class ValidationError(Exception):
    """
    Validation Error
    """


@dataclass
class Config:
    client_id: str
    client_secret: str

    def __post_init__(self):
        errs = []

        if self.client_id:
            if not isinstance(self.client_id, str):
                errs.append("spotify_client_id must be a string")

        if self.client_secret:
            if not isinstance(self.client_secret, str):
                errs.append("spotify_client_secret must be a string")
        if errs:
            raise ValidationError(errs)

    @classmethod
    def from_dict(cls, data: dict):
        return cls(data["client_id"], data["client_secret"])

    @property
    def dict(self) -> dict:
        return asdict(self)


class NotImplementedError(Exception):
    "Not Implemented  / TODO"
