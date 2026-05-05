from pydantic import BaseModel

class DeviceSchema(BaseModel):
    id: int
    device_ip: str
    device_details: str
    config_changed: bool