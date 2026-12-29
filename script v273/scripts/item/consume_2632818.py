# 2632818 - reward from resources/item-box-rewards.tsv (all).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2632818)
item = chr.getConsumeInventory().getItemByItemID(2632818)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2632818)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
