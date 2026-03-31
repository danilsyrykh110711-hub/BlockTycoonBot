from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

All_Farms = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="🪨 Cobble Farm", callback_data="Cobble_Farm"),
            InlineKeyboardButton(text="🌳 Tree Farm", callback_data="Tree_Farm"),
        ],
        [
            InlineKeyboardButton(text="🌾 Wheat Farm", callback_data="Wheat_Farm"),
            InlineKeyboardButton(text="🍄 Mushroom Farm", callback_data="Mushroom_Farm"),
        ],
        [
            InlineKeyboardButton(text="💧 Aquastone Farm", callback_data="Aquastone_Shard_Farm"),
            InlineKeyboardButton(text="🍎 Apple Farm", callback_data="Apple_Farm"),
        ],
        [
            InlineKeyboardButton(text="🍓 Red Berry Farm", callback_data="Red_Berry_Farm"),
            InlineKeyboardButton(text="🌴 Baobab Farm", callback_data="Baobab_Tree_Farm"),
        ],
    ]
)



All_1L_Block = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Dirt", callback_data="Dirt"),
         InlineKeyboardButton(text="Cobble", callback_data="Cobble")],

        [InlineKeyboardButton(text="Sand", callback_data="Sand"),
         InlineKeyboardButton(text="Stone", callback_data="Stone")],

        [InlineKeyboardButton(text="Basalt Block", callback_data="Basalt_Block"),
         InlineKeyboardButton(text="Glass", callback_data="Glass")],

        [InlineKeyboardButton(text="Clay Block", callback_data="Clay_Block"),
         InlineKeyboardButton(text="Stone Bricks", callback_data="Stone_Bricks")],

        [InlineKeyboardButton(text="Basalt Bricks", callback_data="Basalt_Bricks"),
         InlineKeyboardButton(text="Marble Block", callback_data="Marble_Block")],

        [InlineKeyboardButton(text="Brick Block", callback_data="Brick_Block"),
         InlineKeyboardButton(text="Sandstone", callback_data="Sandstone")],

        [InlineKeyboardButton(text="Rough Sandstone", callback_data="Rough_Sandstone"),
         InlineKeyboardButton(text="Marble Bricks", callback_data="Marble_Bricks")],

        [InlineKeyboardButton(text="Stone Pillar", callback_data="Stone_Pillar"),
         InlineKeyboardButton(text="Basalt Pillar", callback_data="Basalt_Pillar")],

        [InlineKeyboardButton(text="Marble Pillar", callback_data="Marble_Pillar"),
         InlineKeyboardButton(text="Cobble Stairs", callback_data="Cobble_Stairs")],

        [InlineKeyboardButton(text="Stone Stairs", callback_data="Stone_Stairs"),
         InlineKeyboardButton(text="Stone Brick Stairs", callback_data="Stone_Brick_Stairs")],

        [InlineKeyboardButton(text="Basalt Stairs", callback_data="Basalt_Stairs"),
         InlineKeyboardButton(text="Basalt Brick Stairs", callback_data="Basalt_Brick_Stairs")],

        [InlineKeyboardButton(text="Brick Stairs", callback_data="Brick_Stairs"),
         InlineKeyboardButton(text="Marble Stairs", callback_data="Marble_Stairs")],

        [InlineKeyboardButton(text="Marble Brick Stairs", callback_data="Marble_Brick_Stairs"),
         InlineKeyboardButton(text="Sandstone Stairs", callback_data="Sandstone_Stairs")],

        [InlineKeyboardButton(text="Rough Sandstone Stairs", callback_data="Rough_Sandstone_Stairs"),
         InlineKeyboardButton(text="Oak Log", callback_data="Oak_Log")],

        [InlineKeyboardButton(text="Ghost Gum Log", callback_data="Ghost_Gum_Log"),
         InlineKeyboardButton(text="Pine Log", callback_data="Pine_Log")],

        [InlineKeyboardButton(text="Palm Log", callback_data="Palm_Log"),
         InlineKeyboardButton(text="Oak Planks", callback_data="Oak_Planks")],

        [InlineKeyboardButton(text="Ghost Gum Planks", callback_data="Ghost_Gum_Planks"),
         InlineKeyboardButton(text="Pine Planks", callback_data="Pine_Planks")],

        [InlineKeyboardButton(text="Palm Planks", callback_data="Palm_Planks"),
         InlineKeyboardButton(text="Oak Stairs", callback_data="Oak_Stairs")],
        [InlineKeyboardButton(text="Ghost Gum Stairs", callback_data="Ghost_Gum_Stairs"),
         InlineKeyboardButton(text="Pine Stairs", callback_data="Pine_Stairs")],

        [InlineKeyboardButton(text="Palm Stairs", callback_data="Palm_Stairs"),
         InlineKeyboardButton(text="Wheat", callback_data="Wheat")],

        [InlineKeyboardButton(text="Potato", callback_data="Potato"),
         InlineKeyboardButton(text="Carrot", callback_data="Carrot")],

        [InlineKeyboardButton(text="Soil", callback_data="Soil")]
    ]
)
