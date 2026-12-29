# 2633320 - reward from resources/item-box-rewards.tsv (choose).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2633320)
item = chr.getConsumeInventory().getItemByItemID(2633320)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2633320)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
