# 2630520 - reward from resources/item-box-rewards.tsv (all).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2630520)
item = chr.getConsumeInventory().getItemByItemID(2630520)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2630520)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
