# 2432420 - reward from resources/item-box-rewards.tsv (all).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2432420)
item = chr.getConsumeInventory().getItemByItemID(2432420)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2432420)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
