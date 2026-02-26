from direct.showbase.ShowBase import ShowBase
from direct.showbase.Loader import Loader
from panda3d.core import SamplerState
from panda3d.core import Vec3
from panda3d.core import NodePath

from panda3d.core import *

class Object(ShowBase):

    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
                texPath: str, posVec: Vec3, scaleVec: float):

        # Creates object and gives it a model.
        self.modelNode = loader.loadModel(modelPath)
        # Adds object to renderer
        self.modelNode.reparentTo(parentNode)
        # Sets Object Position
        self.modelNode.setPos(posVec)
        # Sets Object Scale
        self.modelNode.setScale(scaleVec)
        # Set Node Name
        self.modelNode.setName(nodeName)

        # Loads texture from Assets folder
        tex = loader.loadTexture(texPath)
        # Disables texture filtering (for that low-res look!)
        tex.setMagfilter(SamplerState.FT_nearest)
        # Sets object Texture to objTex
        self.modelNode.setTexture(tex, 1)

class Drone(Object):

    droneCount = 0

    # Initialises Drone Class
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):
        super().__init__(loader, modelPath, parentNode, nodeName, texPath, posVec, scaleVec)

class Planet(Object):

    # Initialises Planet Class
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):

        super().__init__(loader, modelPath, parentNode, nodeName, texPath, posVec, scaleVec)

class Universe(Object):

    # Initialises Universe Class
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):

        super().__init__(loader, modelPath, parentNode, nodeName, texPath, posVec, scaleVec)

class SpaceStation(Object):

    # Initialises Space Station Class
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):

        super().__init__(loader, modelPath, parentNode, nodeName, texPath, posVec, scaleVec)

class Spaceship(Object):

    # Initialises Spaceship/Hero Class
    def __init__(self, loader: Loader, modelPath: str, parentNode: NodePath, nodeName: str, 
        texPath: str, posVec: Vec3, scaleVec: float):

        super().__init__(loader, modelPath, parentNode, nodeName, texPath, posVec, scaleVec)