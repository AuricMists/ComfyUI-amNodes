"""
@author: Auric Mists
@title: AM Custom Nodes for ComfyUI
@nickname: AM Custom Nodes
@description: Various nodes to provide functionality not easily offered by other nodes - a custom checkpoint and unet loader plus others - see source files for more details
"""

from .AM_custom_nodes import NODE_CLASS_MAPPINGS

WEB_DIRECTORY = "./js"

__all__ = ['NODE_CLASS_MAPPINGS']
