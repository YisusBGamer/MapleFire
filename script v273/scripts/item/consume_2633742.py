# 2633742 - reward from resources/item-box-rewards.tsv (all).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2633742)
item = chr.getConsumeInventory().getItemByItemID(2633742)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2633742)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
