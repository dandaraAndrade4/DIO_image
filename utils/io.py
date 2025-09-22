from skimage.io import imread, imsave

def load_image(path):
    return imread(path)

def save_image(path, image):
    imsave(path, image)