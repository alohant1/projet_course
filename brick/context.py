from django.db.models import Count




def categories(request):
    from brick.models import Category

    return {'categories': Category.objects.annotate(
             cnt=Count('goods'))}
