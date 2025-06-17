from gdpc import Editor, Block, geometry

editor = Editor(buffering=True)
buildArea = editor.getBuildArea()

startX, startY, startZ = buildArea.begin
endX, endY, endZ = buildArea.last

editor.loadWorldSlice(cache=True)
heightMap = editor.worldSlice.heightmaps["MOTION_BLOCKING_NO_LEAVES"]

def build_walls():
    print("Building perimeter walls...")
    for x in range(startX, endX + 1):
        # West Wall
        y = heightMap[(x - startX), 0]
        if (editor.getBlock((x, y - 1, startZ)).id != "minecraft:water"):
            geometry.placeCuboid(editor, (x, y, startZ), (x, y, startZ + 1), Block("diorite"))
            geometry.placeCuboid(editor, (x, y + 1, startZ), (x, y + 5, startZ), Block("diorite_wall"))
        # East Wall
        y = heightMap[(x-startX), (endZ-startZ)]
        if (editor.getBlock((x, y - 1, endZ)).id != "minecraft:water"):
            geometry.placeCuboid(editor, (x, y, endZ - 1), (x, y, endZ), Block("diorite"))
            geometry.placeCuboid(editor, (x, y + 1, endZ), (x, y + 5, endZ), Block("diorite_wall"))

    for z in range(startZ, endZ+1):
        # South Wall
        y = heightMap[0, (z-startZ)]
        if (editor.getBlock((startX, y - 1, z)).id != "minecraft:water"):
            geometry.placeCuboid(editor, (startX, y, z), (startX + 1, y, z), Block("diorite"))
            geometry.placeCuboid(editor, (startX, y + 1, z), (startX, y + 5, z), Block("diorite_wall"))
        # North Wall
        y = heightMap[(endX-startX), (z-startZ)]
        if (editor.getBlock((startX, y - 1, z)).id != "minecraft:water"):
            geometry.placeCuboid(editor, (endX - 1, y, z), (endX, y, z), Block("diorite"))
            geometry.placeCuboid(editor, (endX, y + 1, z), (endX, y + 5, z), Block("diorite_wall"))

def getCenterOfBuildArea():
    x = startX + round((endX - startX) / 2)
    z = startZ + round((endZ - startZ) / 2)

    return x, z

def build_town_center():
    x, z = getCenterOfBuildArea()
    y = heightMap[x - startX, z - startZ]

    print(f"Building town center at position {x}, {y}, {z} ")
    geometry.placeCuboid(editor, (x - 3, y - 1, z - 3), (x + 3, y, z + 3), Block("stone_bricks"))


def main():
    build_town_center()

if __name__ == "__main__":
    main()