def farbfeld(file: bytes) -> list:
    """
    Convert farbfeld file into an array of RGBA colors
    Usage: farbfeld(open("file.ff", "rb"))
    """
    if file[:8] != b'farbfeld':
        raise ValueError("file does not have farbfeld header")
    
    pixels = [file[i:i+4] for i in range(16, len(file), 4)]
    color_array = [list(x) for x in pixels]
    return [color_array[i:i+file[8:12]] for i in range(0, len(color_array), file[8:12])]