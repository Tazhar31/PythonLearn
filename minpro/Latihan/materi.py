print("materi 7 - python data structures")
print("=================================")

#set -> { } -> tidak berurutan, berubah, tidak duplikat
game_amon = {"Valorant", "Tekken 8",}
game_evan = {"Valorant", "Genshin Impact",}
print("game kesukaan amon:", game_amon)
print("game kesukaan evan:", game_evan)
#.add
game_amon.add("Black Myth")
print("game baru amon:", game_amon)
game_evan.add("PUBG")
#.remove
game_evan.remove("Genshin Impact")
print("game baru evan:", game_evan)
#.len()
print("jumlah game amon:", len(game_amon))
print("jumlah game evan:", len(game_evan))
#.union() -> gabungin 2 set
game_semua = game_amon.union(game_evan)
print("gabungan game amon dan evan:", game_semua)
print("jumlah game keseluruhan:", len(game_semua))
#.intersection() -> ambil game yang sama
game_sama = game_amon.intersection(game_evan)
print("game yang sama:", game_sama)
print("jumlah game yang sama:", len(game_sama))
#.difference() -> ambil game yang hanya ada di set pertama
game_amon_hanya = game_amon.difference(game_evan)
game_evan_hanya = game_evan.difference(game_amon)
print("game yang hanya ada di amon:", game_amon_hanya)
print("game yang hanya ada di evan", game_evan_hanya)

print("<===============<><><>===============>")

#Dictionary -> {key: value} -> tidak berurutan, berubah, duplikat key tidak boleh ada
koleksi_anime = {
    "One_Piece": "uta",
    "AishangTaDe_liyou": "Li Shiya",
    "Roshidere": "Alya",
    "KimiNi_Todoke": "Sawako kurounoma",
    "waifu_dan_bias": {
        "waifu_1": "Seiha",
        "waifu_2": "Sawako",
        "bias_1": "Kang_Haerin",
        "bias_2": "Shin_Haein"
    }
}
print("koleksi anime:", koleksi_anime)
print("anime pertama:", koleksi_anime["One_Piece"])
print("bias:", koleksi_anime["waifu_dan_bias"]["bias_2"])
