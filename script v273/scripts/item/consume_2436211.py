# 2436211 - reward from resources/item-box-rewards.tsv (choose).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2436211)
item = chr.getConsumeInventory().getItemByItemID(2436211)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2436211)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
