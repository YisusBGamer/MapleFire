# 2438978 - reward from resources/item-box-rewards.tsv (all).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2438978)
item = chr.getConsumeInventory().getItemByItemID(2438978)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2438978)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
