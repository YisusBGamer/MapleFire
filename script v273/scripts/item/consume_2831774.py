# 2831774 - reward from resources/item-box-rewards.tsv (choose).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2831774)
item = chr.getConsumeInventory().getItemByItemID(2831774)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2831774)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
