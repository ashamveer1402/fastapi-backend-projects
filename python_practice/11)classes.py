class device:
    def __init__(self,name:str) ->None:
        self.name=name

    def info(self):
        return f"device : {self.name}"


class sensornode(device):
    def __init__(self,name:str,sample_hz:int)->None:
        super().__init__(name)
        self.sample_hz=sample_hz

    def info(self)->str:
        return f"{super().info()} ({self.sample_hz} hz)"


node=sensornode("mcp",120)
print(node.info())
print(device.info(node))