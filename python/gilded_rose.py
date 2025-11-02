class GildedRose(object):
    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            if item.name == "Aged Brie":
                new_quality, new_sell_in = _calculate_new_quality_and_new_sell_in_of_aged_brie(item)
                item.quality = new_quality
                item.sell_in = new_sell_in
            elif item.name == "Backstage passes to a TAFKAL80ETC concert":
                new_quality, new_sell_in = _calculate_new_quality_and_new_sell_in_of_backstage_passes(item)
                item.quality = new_quality
                item.sell_in = new_sell_in
            elif item.name == "Sulfuras, Hand of Ragnaros":
                new_quality, new_sell_in = _calculate_new_quality_and_new_sell_in_of_sulfuras(item)
                item.quality = new_quality
                item.sell_in = new_sell_in
            else:
                new_quality, new_sell_in = _calculate_new_quality_and_new_sell_in_of_normal_items(item)
                item.quality = new_quality
                item.sell_in = new_sell_in


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)

def _calculate_new_quality_and_new_sell_in_of_aged_brie(item):
    def _quality_adjustment(item):
        if item.sell_in < 1:
            return 2
        else:
            return 1
    min_quality = 0
    max_quality = 50
    sell_in_adjustment = -1
    return (
        min(max(min_quality, item.quality + _quality_adjustment(item)), max_quality),
        item.sell_in + sell_in_adjustment
    )

def _calculate_new_quality_and_new_sell_in_of_backstage_passes(item):
    def _quality_adjustment(item):
        if 11 <= item.sell_in:
            return 1
        elif 6 <= item.sell_in < 11:
            return 2
        elif 1 <= item.sell_in < 6:
            return 3
        elif item.sell_in < 1:
            return -item.quality
    min_quality = 0
    max_quality = 50
    sell_in_adjustment = -1
    return (
        min(max(min_quality, item.quality + _quality_adjustment(item)), max_quality),
        item.sell_in + sell_in_adjustment
    )

def _calculate_new_quality_and_new_sell_in_of_sulfuras(item):
    def _quality_adjustment(item):
        return 0
    min_quality = 80
    max_quality = 80
    sell_in_adjustment = 0
    return (
        min(max(min_quality, item.quality + _quality_adjustment(item)), max_quality),
        item.sell_in + sell_in_adjustment
    )

def _calculate_new_quality_and_new_sell_in_of_normal_items(item):
    def _quality_adjustment(item):
        if item.sell_in < 1:
            return -2
        else:
            return -1
    min_quality = 0
    max_quality = 50
    sell_in_adjustment = -1
    return (
        min(max(min_quality, item.quality + _quality_adjustment(item)), max_quality),
        item.sell_in + sell_in_adjustment
    )

