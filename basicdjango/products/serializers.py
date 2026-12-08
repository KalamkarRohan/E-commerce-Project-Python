from rest_framework import serializers
from .models import Products,Category,Tag
class CategorySerializer(serializers.ModelSerializer):
  class  Meta:
    model = Category
    fields = '__all__'
  
class TagSerializer(serializers.ModelSerializer):
  class Meta:
    model = Tag
    fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
  # category = serializers.StringRelatedField()
  tags = TagSerializer(read_only = True)
  category = CategorySerializer(read_only = True)
  category_id = serializers.PrimaryKeyRelatedField(
    queryset = Category.objects.all(),
    source = 'category',
    write_only = True
  )
  class Meta:
    model = Products
    fields = "__all__"
    
  def validate_name(self,value):
      if len(value) < 3:
        raise serializers.ValidationError(
          "Name should more than 3 characters"
        )
      return value

