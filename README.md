
# Farbfeld for Python in 11 lines

Super simple farbfeld library in Python

## Examples

The `farbfeld` functions takes `bytes`.

Print the grid of pixels in the file:

```py
from farbfeld import farbfeld
with open("image.ff", "rb") as file:
    print(farbfeld(file.read()))
```

Read a file and show it using `matplotlib`:

```py
from farbfeld import farbfeld
import numpy as np
import matplotlib.pyplot as plt

with open('image.ff', 'rb') as f:
    data = farbfeld(f.read())
    data_8bit = np.array(data).astype(np.uint8)
    plt.imshow(data_8bit, interpolation='nearest')
    plt.show()
```

License: `MIT`