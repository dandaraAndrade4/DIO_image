import matplotlib.pyplot as plt

def show_image(image, title="Image", cmap_type=None):
    plt.imshow(image, cmap=cmap_type)
    plt.title(title)
    plt.axis('off')
    plt.show()