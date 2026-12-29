# 5681263 - reward from resources/item-box-rewards.tsv (choose).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(5681263)
item = chr.getConsumeInventory().getItemByItemID(5681263)
if item is None:
    item = chr.getCashInventory().getItemByItemID(5681263)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
