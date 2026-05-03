from django.db.models import Count




def categories(request):
    from brick.models import Category

    return {'categories': Category.objects.annotate(
             cnt=Count('goods')).filter(cnt__gt=0)}


def bestsellers(request):
    from brick.models import Goods

    return {'bestsellers': Goods.objects.filter(is_bestseller=True)}
