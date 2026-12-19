from pathlib import Path
import random

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[1]
BLOCKS = ROOT / "src/main/resources/assets/minecraft/textures/block"
ITEMS = ROOT / "src/main/resources/assets/minecraft/textures/item"
random.seed(2026)


def pixel_noise(size, base, variants, seed=None):
    rng = random.Random(seed)
    image = Image.new("RGB", (size, size), base)
    draw = ImageDraw.Draw(image)
    for y in range(size):
        for x in range(size):
            if rng.random() < 0.42:
                draw.point((x, y), fill=rng.choice(variants))
    return image


def speckled(size, base, variants, count, seed=None):
    rng = random.Random(seed)
    image = pixel_noise(size, base, variants, seed)
    draw = ImageDraw.Draw(image)
    for _ in range(count):
        x = rng.randrange(size)
        y = rng.randrange(size)
        color = rng.choice(variants)
        draw.rectangle((x, y, min(size - 1, x + 1), min(size - 1, y + 1)), fill=color)
    return image


def save(path, image):
    path.parent.mkdir(parents=True, exist_ok=True)
    image.resize((32, 32), Image.Resampling.NEAREST).save(path)


def block(name, base, variants, count=100):
    save(BLOCKS / f"{name}.png", speckled(16, base, variants, count, name))


def ore(name, ore_color):
    image = pixel_noise(16, "#9A9A96", ["#B9B5A6", "#777975", "#D1CDBE"], name)
    draw = ImageDraw.Draw(image)
    for i in range(17):
        x = random.Random(name + str(i)).randrange(2, 14)
        y = random.Random(name + str(i + 31)).randrange(2, 14)
        draw.rectangle((x - 1, y - 1, x + 1, y + 1), fill=ore_color)
        draw.point((x - 1, y), fill="#F4E7BC")
    save(BLOCKS / f"{name}.png", image)


def item(name, image):
    save(ITEMS / f"{name}.png", image)


def tool(name, handle, metal):
    size = 16
    image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.line((4, 12, 12, 4), fill=handle, width=3)
    draw.line((5, 11, 13, 3), fill="#E0B06A", width=1)
    draw.polygon([(11, 1), (15, 2), (13, 7), (9, 5)], fill=metal)
    draw.line((11, 1, 15, 2), fill="#FFF2C7", width=1)
    item(name, image)


def sword(name, metal, accent="#FFF3C4"):
    size = 16
    image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.line((4, 12, 12, 4), fill="#8B5A32", width=3)
    draw.polygon([(11, 1), (14, 3), (10, 8), (7, 11), (6, 10), (9, 6)], fill=metal)
    draw.line((12, 2, 9, 7), fill=accent, width=1)
    draw.line((3, 11, 7, 15), fill="#B48A57", width=2)
    item(name, image)


def gem(name, color, highlight):
    image = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.polygon([(8, 1), (14, 6), (12, 13), (8, 15), (4, 13), (2, 6)], fill=color)
    draw.polygon([(8, 1), (10, 6), (8, 10), (6, 6)], fill=highlight)
    draw.line((8, 1, 12, 13), fill="#FFFFFF", width=1)
    item(name, image)


# Terrain
block("dirt", "#73513A", ["#8D6748", "#5D402D", "#A17851"], 150)
block("stone", "#7F817E", ["#6A6D69", "#A2A49F", "#5A5E59"], 150)
block("cobblestone", "#777A75", ["#5D625D", "#979991", "#4D514C"], 160)
block("sand", "#CBB875", ["#E2D28F", "#AFA05F", "#F1DF9D"], 120)
block("gravel", "#85847A", ["#686860", "#A6A49A", "#C1BEA9"], 130)
block("grass_block_top", "#5B9D45", ["#79B94F", "#3D7C35", "#A1C95F"], 180)
block("oak_planks", "#A56F3B", ["#C18B4D", "#79502F", "#D2A15E"], 100)
block("birch_planks", "#D4C58A", ["#F0E0A6", "#B5A568", "#EEE3B7"], 100)
block("spruce_planks", "#705139", ["#8A6545", "#553D2C", "#9C7350"], 100)
block("jungle_planks", "#AA743A", ["#C28B48", "#83552C", "#D0A45D"], 100)
block("acacia_planks", "#B86B42", ["#D1834F", "#8E4E33", "#DC9966"], 100)
block("dark_oak_planks", "#58402B", ["#725238", "#3C2C20", "#806046"], 100)
block("oak_log", "#835A36", ["#A77947", "#624126", "#C3935A"], 140)
block("oak_log_top", "#B68A54", ["#D2AC70", "#825B37", "#E2C184"], 90)
block("birch_log", "#DDD3AB", ["#EEE7C7", "#C2B68D", "#8D8060"], 120)
block("spruce_log", "#604937", ["#7C6046", "#49382A", "#917356"], 120)
block("oak_leaves", "#4F8138", ["#6DA647", "#35672F", "#87B65A"], 160)
block("spruce_leaves", "#315F38", ["#477B45", "#244B2E", "#5A8D50"], 160)
block("birch_leaves", "#79A64A", ["#95BC60", "#5D8D3D", "#AACD74"], 160)
block("bricks", "#A95C46", ["#C4785A", "#7D4237", "#DC946E"], 130)
block("clay", "#A3A2A7", ["#C1C0C5", "#7D7C84", "#D7D5D0"], 100)
block("obsidian", "#2D2443", ["#44365F", "#1A1630", "#65517F"], 150)
block("bedrock", "#4A4A48", ["#66645F", "#30312F", "#85827A"], 160)
block("netherrack", "#70413B", ["#8C5148", "#51302E", "#A36555"], 150)
block("deepslate", "#4B4C4C", ["#626461", "#383A3A", "#757875"], 150)
block("deepslate_bricks", "#545654", ["#747774", "#3E403E", "#8C918C"], 180)
block("glass", "#B9E1E7", ["#D7F4F4", "#91BBC4", "#EFFDFC"], 50)
block("ice", "#A6D6E8", ["#D2EFF5", "#78B2CE", "#EDF9FA"], 70)
block("packed_ice", "#82BDD5", ["#A7D8E8", "#5E9BB9", "#C7ECF3"], 90)
block("snow", "#EAF5F2", ["#FFFFFF", "#C9DCD9", "#DCEBE8"], 100)
block("glowstone", "#CFAE55", ["#F0D66E", "#A48A3F", "#FFECA0"], 140)
block("bookshelf", "#7F5A37", ["#A27648", "#553923", "#C18E58"], 150)
block("crafting_table_top", "#A77743", ["#C29356", "#775330", "#E0B36C"], 140)
block("crafting_table_front", "#A77743", ["#C29356", "#775330", "#E0B36C"], 140)
block("crafting_table_side", "#A77743", ["#C29356", "#775330", "#E0B36C"], 140)
block("furnace_front", "#777A78", ["#A1A39F", "#555753", "#C1C3BE"], 120)
block("furnace_front_on", "#777A78", ["#A1A39F", "#555753", "#C1C3BE"], 120)
block("furnace_side", "#777A78", ["#A1A39F", "#555753", "#C1C3BE"], 120)
block("furnace_top", "#777A78", ["#A1A39F", "#555753", "#C1C3BE"], 120)

# Ore and mineral blocks
ore("coal_ore", "#383B3A")
ore("iron_ore", "#C29A74")
ore("gold_ore", "#E1B94C")
ore("diamond_ore", "#65D9CF")
ore("emerald_ore", "#55C66F")
ore("lapis_ore", "#4F73C7")
ore("redstone_ore", "#C64A45")
ore("copper_ore", "#B66F52")
block("coal_block", "#2F3332", ["#484B49", "#202221", "#5E625F"], 150)
block("iron_block", "#C7C6B9", ["#EAE8D9", "#918F84", "#FFFFFF"], 120)
block("gold_block", "#D9B44A", ["#F2D46F", "#A98530", "#FFE98F"], 120)
block("diamond_block", "#58CFC4", ["#82E7DE", "#359B98", "#B0FFF7"], 120)
block("emerald_block", "#45A95C", ["#6BC77B", "#317A43", "#91DEA0"], 120)
block("lapis_block", "#355EA8", ["#507AC6", "#24457F", "#6B94D9"], 120)
block("redstone_block", "#A93D39", ["#C95A50", "#7D2E2C", "#DF7568"], 120)
block("copper_block", "#B86C50", ["#D28A66", "#87503F", "#E8A77C"], 120)

# Water, lava and utility blocks
block("water_still", "#3D82C6", ["#67A7DB", "#2C659F", "#87BCE3"], 180)
block("lava_still", "#D66A32", ["#F19A3F", "#A94725", "#FFC66B"], 180)
block("tnt_side", "#B64C43", ["#D56A58", "#84382F", "#E28A74"], 120)
block("tnt_top", "#C76A55", ["#E28A70", "#994A3D", "#F0A58B"], 100)
block("tnt_bottom", "#8F3D35", ["#AE5548", "#672B26", "#C96C5C"], 100)

# Items
gem("diamond", "#58CFC4", "#B8FFF7")
gem("emerald", "#45A95C", "#A0E9AB")
gem("lapis_lazuli", "#355EA8", "#8BAEF1")
gem("quartz", "#E2DDD0", "#FFFFFF")

for name, color in [
    ("iron_ingot", "#C7C6B9"), ("gold_ingot", "#D9B44A"),
    ("copper_ingot", "#B86C50"), ("netherite_ingot", "#4A4144"),
]:
    image = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.polygon([(2, 5), (13, 3), (15, 7), (4, 11)], fill=color)
    draw.line((2, 5, 13, 3), fill="#FFF8D7", width=1)
    item(name, image)

item("coal", pixel_noise(16, "#252525", ["#3D3D3D", "#161616", "#555555"], "coal"))
item("charcoal", pixel_noise(16, "#302D29", ["#4A4540", "#1E1C1A", "#5D5750"], "charcoal"))
item("redstone", pixel_noise(16, "#A93D39", ["#D54C47", "#7C302D", "#EC735F"], "redstone"))
item("flint", pixel_noise(16, "#4E4F4C", ["#74766F", "#333431", "#A0A39A"], "flint"))
item("bone", Image.new("RGBA", (16, 16), (0, 0, 0, 0)))

image = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
draw = ImageDraw.Draw(image)
draw.line((3, 8, 13, 8), fill="#E6DFC6", width=3)
draw.ellipse((1, 6, 5, 10), fill="#F5F0D9")
draw.ellipse((11, 6, 15, 10), fill="#F5F0D9")
item("bone", image)

item("stick", pixel_noise(16, "#8B5A32", ["#A97847", "#684329", "#C19660"], "stick"))

for name in ("wooden_sword", "wooden_pickaxe", "wooden_axe", "wooden_shovel", "wooden_hoe"):
    tool(name, "#8B5A32", "#A97948")
sword("stone_sword", "#9A9A96")
tool("stone_pickaxe", "#8B5A32", "#9A9A96")
tool("stone_axe", "#8B5A32", "#9A9A96")
tool("stone_shovel", "#8B5A32", "#9A9A96")
tool("stone_hoe", "#8B5A32", "#9A9A96")
sword("iron_sword", "#C7C6B9")
tool("iron_pickaxe", "#8B5A32", "#C7C6B9")
tool("iron_axe", "#8B5A32", "#C7C6B9")
tool("iron_shovel", "#8B5A32", "#C7C6B9")
tool("iron_hoe", "#8B5A32", "#C7C6B9")
sword("golden_sword", "#D9B44A")
tool("golden_pickaxe", "#8B5A32", "#D9B44A")
tool("golden_axe", "#8B5A32", "#D9B44A")
tool("golden_shovel", "#8B5A32", "#D9B44A")
tool("golden_hoe", "#8B5A32", "#D9B44A")
sword("diamond_sword", "#58CFC4")
tool("diamond_pickaxe", "#8B5A32", "#58CFC4")
tool("diamond_axe", "#8B5A32", "#58CFC4")
tool("diamond_shovel", "#8B5A32", "#58CFC4")
tool("diamond_hoe", "#8B5A32", "#58CFC4")
sword("netherite_sword", "#4A4144", "#BCA6B0")
tool("netherite_pickaxe", "#5A4632", "#4A4144")
tool("netherite_axe", "#5A4632", "#4A4144")
tool("netherite_shovel", "#5A4632", "#4A4144")
tool("netherite_hoe", "#5A4632", "#4A4144")

# Food
for name, base, variants in [
    ("apple", "#C84B45", ["#E66C56", "#9D342F", "#F08A6E"]),
    ("bread", "#C08A4A", ["#DCAE63", "#98673A", "#E5C184"]),
    ("carrot", "#D97835", ["#F09A4A", "#B85B2C", "#FFC173"]),
    ("potato", "#B79A67", ["#D1B57D", "#8F7951", "#E5CA99"]),
    ("beef", "#A84C43", ["#C66D60", "#80372F", "#E08B7C"]),
    ("cooked_beef", "#7A4938", ["#A26850", "#5B372B", "#C58A69"]),
    ("porkchop", "#C98A86", ["#E1AAA2", "#A66B68", "#F1C4B8"]),
    ("cooked_porkchop", "#A26850", ["#C58A69", "#7A4938", "#DBA981"]),
    ("chicken", "#C9A55F", ["#E1C47D", "#A27D46", "#F1DDA1"]),
    ("cooked_chicken", "#A96C3F", ["#C78A54", "#7B4B30", "#DBA66C"]),
]:
    item(name, pixel_noise(16, base, variants, name))

item("wheat", pixel_noise(16, "#C8A94D", ["#E2C85F", "#A8893A", "#F1D887"], "wheat"))
item("wheat_seeds", pixel_noise(16, "#6E7E3B", ["#94A84E", "#4D602C", "#B6C66A"], "wheat_seeds"))
item("gunpowder", pixel_noise(16, "#666866", ["#858784", "#4A4C4A", "#A0A39F"], "gunpowder"))
item("paper", pixel_noise(16, "#DDD8C5", ["#F2EDD8", "#BBB49D", "#FFFBEA"], "paper"))
item("book", pixel_noise(16, "#A55B4A", ["#C47860", "#7E4035", "#D99A7E"], "book"))
