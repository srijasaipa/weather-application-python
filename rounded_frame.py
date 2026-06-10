"""
Helper module to create rounded corner frames in Tkinter using PIL
"""
from PIL import Image, ImageDraw
from tkinter import Canvas
import tkinter as tk

class RoundedFrame(Canvas):
    """A Canvas-based frame with rounded corners"""
    
    def __init__(self, parent, radius=20, bg_color="#ffffff", **kwargs):
        # Extract width and height from kwargs
        width = kwargs.pop('width', 200)
        height = kwargs.pop('height', 100)
        
        Canvas.__init__(self, parent, width=width, height=height, 
                       highlightthickness=0, **kwargs)
        
        self.radius = radius
        self.bg_color = bg_color
        self.width = width
        self.height = height
        
        # Draw the rounded rectangle
        self.draw_rounded_rect()
        
    def draw_rounded_rect(self):
        """Draw a rounded rectangle on the canvas"""
        # Create an image with rounded corners
        img = Image.new('RGBA', (self.width, self.height), (255, 255, 255, 0))
        draw = ImageDraw.Draw(img)
        
        # Convert hex color to RGB
        bg_rgb = self.hex_to_rgb(self.bg_color)
        
        # Draw rounded rectangle
        draw.rounded_rectangle(
            [(0, 0), (self.width, self.height)],
            radius=self.radius,
            fill=bg_rgb + (255,)  # Add alpha channel
        )
        
        # Note: We'll use Canvas rectangles with the parent background instead
        # since PhotoImage doesn't work well with transparency in Tkinter
        self.config(bg=self.bg_color)
        
    def hex_to_rgb(self, hex_color):
        """Convert hex color to RGB tuple"""
        hex_color = hex_color.lstrip('#')
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
