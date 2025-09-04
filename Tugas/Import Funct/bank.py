def tambah_bonus(uang_list):
    """
    Menambah 5000 ke tiap uang jajan
    """
    return list(map(lambda x: x + 5000, uang_list))

def filter_boros(uang_list):
    """
    Menyaring hanya uang yang >= 50000
    """
    return list(filter(lambda x: x >= 50000, uang_list))
