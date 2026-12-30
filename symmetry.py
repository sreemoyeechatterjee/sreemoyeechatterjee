"""Run with Python 3 and NumPy. No downloads or external data required."""
import numpy as np

LABELS = np.array([4, 6, 8])
ANGLES = np.arange(120) * (2 * np.pi / 120)


def sample(rng, per_class):
    """Sample distances from the centre to a synthetic flower outline."""
    y = np.repeat(LABELS, per_class)
    phase = rng.uniform(-0.03, 0.03, (len(y), 1))
    amplitude = rng.uniform(0.12, 0.32, (len(y), 1))
    wave = y[:, None] * (ANGLES - phase)
    radius = 1 + amplitude * np.cos(wave) + 0.04 * np.cos(2 * wave)
    return radius + rng.normal(0, 0.08, radius.shape), y


def spectrum(x):
    # Ignore the mean radius. A circular shift changes phase, not magnitude.
    return np.abs(np.fft.rfft(x, axis=1))[:, 1:]


def predict(train, labels, test):
    centres = np.stack([train[labels == k].mean(axis=0) for k in LABELS])
    distances = np.linalg.norm(test[:, None, :] - centres, axis=2)
    return LABELS[distances.argmin(axis=1)]


def experiment(seed=42):
    rng = np.random.default_rng(seed)
    train, y = sample(rng, 100)
    test, truth = sample(rng, 60)
    rotated = np.stack([np.roll(row, rng.integers(120)) for row in test])
    assert np.allclose(spectrum(test), spectrum(rotated))
    for name, transform in [('Raw radii', np.asarray), ('Fourier magnitudes', spectrum)]:
        for condition, data in [('Aligned', test), ('Rotated', rotated)]:
            guesses = predict(transform(train), y, transform(data))
            hits = int(np.sum(guesses == truth))
            print(f'{name:20} {condition:8} {hits:3}/{len(truth)}   {hits/len(truth):.1%}')


if __name__ == '__main__':
    experiment()
