from skimage.transform import resize, rotate

def resize_image(image, width, height):
    return resize(image, (height, width))

def rotate_image(image, angle):
    return rotate(image, angle)