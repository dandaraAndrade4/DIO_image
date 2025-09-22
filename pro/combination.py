import numpy as np
from skimage.color import rgb2gray
from skimage.exposure import match_histograms
from skimage.metrics import structural_similarity

def find_difference(image1, image2):
    """
    Compara duas imagens de mesmo tamanho e retorna a diferença normalizada.
    """
    assert image1.shape == image2.shape, "As imagens precisam ter o mesmo tamanho."
    gray1 = rgb2gray(image1)
    gray2 = rgb2gray(image2)

    score, diff = structural_similarity(gray1, gray2, full=True)
    print(f"Similaridade entre as imagens: {score:.4f}")
    norm_diff = (diff - np.min(diff)) / (np.max(diff) - np.min(diff))
    return norm_diff

def transfer_histogram(image1, image2):
    """
    Ajusta o histograma de image1 para ficar semelhante ao de image2.
    """
    matched = match_histograms(image1, image2, channel_axis=-1)
    return matched