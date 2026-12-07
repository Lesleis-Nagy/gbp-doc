# Set up virtual environment

```
C:\Users\lesnagy\PyEnvs\pyenv01\Scripts\activate
```

# Building

```
python -m sphinx -b html . _build/html
```

# Viewing

```
python -m http.server -d _build/html
```

# Compiling images
```
mmdc -i figures/coolfit-structure.mmd -o figures/coolfit-structure.png
```

# Rebuilding the coolfit download

Run this after any change to the files in `coolfit/` (delete the old zip first):
```
python -m zipfile -c downloads/coolfit.zip coolfit
```

# The working directory
```
 C:\Users\lesnagy\Projects\git-best-practices-doc\trunk
```