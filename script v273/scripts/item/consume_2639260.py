# 2639260 - reward from resources/item-box-rewards.tsv (choose).
from net.swordie.ms.client.character.items import ItemBoxRewards

box = ItemBoxRewards.get(2639260)
item = chr.getConsumeInventory().getItemByItemID(2639260)
if item is None:
    item = chr.getCashInventory().getItemByItemID(2639260)
why = ItemBoxRewards.open(chr, item, ItemBoxRewards.rewardsFor(chr, box)) if box is not None else "This box can't be opened."
if why is not None:
    sm.sendSayOkay(why)
