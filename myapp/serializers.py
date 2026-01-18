from rest_framework import serializers
from django.core.validators import EmailValidator
from rest_framework.exceptions import ValidationError
from .models import *
import phonenumbers
from phonenumbers.phonenumberutil import NumberParseException

class SiteSettingsSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    
    class Meta:
        model = SiteSettings
        fields = ['id','name', 'key','title','type','text','description','image', 'url','created_at','updated_at']
        read_only_fields = ['created_at', 'updated_at']
    
    def get_image(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None

class NavigationSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = NavigationSection
        fields = '__all__'

class NavigationSerializer(serializers.ModelSerializer):
    section_name = serializers.CharField(source='section.name', read_only=True)
    class Meta:
        model = Navigation
        fields = ['id', 'section','section_name', 'name', 'slug', 'url', 'type', 'rank', 'status', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class GallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = Gallery
        fields = [
            'id', 'title', 'description', 'image', 'rank', 'status',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        if instance.image:
            request = self.context.get('request')
            if request:
                representation['image'] = request.build_absolute_uri(instance.image.url)
            else:
                 representation['image'] = instance.image.url
        return representation

class FaqSerializer(serializers.ModelSerializer):
    class Meta:
        model = Faq
        fields = [
            'id', 'question', 'answer', 'rank', 'status',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

    def validate_question(self, value):
        instance = getattr(self, 'instance', None)
        if Faq.objects.filter(question=value).exclude(pk=instance.pk if instance else None).exists():
            raise serializers.ValidationError("A FAQ with this question already exists.")
        return value

class BlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = [
            'id', 'title', 'description', 'content', 'rank', 'status',
            'read_time', 'meta_title', 'meta_description', 'meta_keywords',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

    def validate_title(self, value):
        instance = getattr(self, 'instance', None)
        if Blog.objects.filter(title=value).exclude(pk=instance.pk if instance else None).exists():
            raise serializers.ValidationError("A blog with this title already exists.")
        return value

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ['id', 'name', 'email', 'phone', 'subject', 'message', 'created_at']
        read_only_fields = ['created_at']

    def validate_phone(self, value):
        # Phone is optional, skip validation if not provided or empty
        if not value or value.strip() == '':
            return value
        
        # Try to parse and validate, but be lenient
        try:
            # Try parsing with a default region (e.g., 'AE' for UAE, or None for international)
            parsed_number = phonenumbers.parse(value, 'AE')
            if phonenumbers.is_valid_number(parsed_number):
                # Return the formatted number
                return phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.E164)
        except NumberParseException:
            # If parsing fails, just return the original value (lenient approach)
            pass
        
        # Return original value even if validation fails (lenient)
        return value

    def validate_email(self, value):
        """Ensure email is provided and valid"""
        if not value:
            raise serializers.ValidationError("Email is required.")
        email_validator = EmailValidator()
        try:
            email_validator(value)
        except ValidationError:
            raise serializers.ValidationError("Enter a valid email address.")
        return value

class HeroSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeroSection
        fields = [
            'id', 'title', 'subtitle', 'description', 'image', 'button_text',
            'rank', 'status', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

    def validate_title(self, value):
        instance = getattr(self, 'instance', None)
        if HeroSection.objects.filter(title=value).exclude(pk=instance.pk if instance else None).exists():
            raise serializers.ValidationError("A Hero Section with this title already exists.")
        return value

class UniqueSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = UniqueSection
        fields = [
            'id', 'title', 'sub_title', 'description', 'image_1', 'image_2'
        ]

    def validate_title(self, value):
        instance = getattr(self, 'instance', None)
        if UniqueSection.objects.filter(title=value).exclude(pk=instance.pk if instance else None).exists():
            raise serializers.ValidationError("A Unique Section with this title already exists.")
        return value

    def validate_sub_title(self, value):
        instance = getattr(self, 'instance', None)
        if UniqueSection.objects.filter(sub_title=value).exclude(pk=instance.pk if instance else None).exists():
            raise serializers.ValidationError("A Unique Section with this sub title already exists.")
        return value

class HomeStatisticsSerializer(serializers.ModelSerializer):
    background_image = serializers.ImageField(required=False, allow_null=True, use_url=True)
    
    class Meta:
        model = HomeStatistics
        fields = [
            'id', 'title', 'background_image', 'stats', 'features',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        if instance.background_image:
            request = self.context.get('request')
            if request:
                representation['background_image'] = request.build_absolute_uri(instance.background_image.url)
        return representation

class AboutPageSerializer(serializers.ModelSerializer):
    hero_image = serializers.SerializerMethodField()
    mission_image = serializers.SerializerMethodField()
    vision_image = serializers.SerializerMethodField()
    
    class Meta:
        model = AboutPage
        fields = [
            'id', 'hero_title', 'hero_subtitle', 'hero_image',
            'mission_title', 'mission_description', 'mission_image',
            'vision_title', 'vision_description', 'vision_image',
            'values_title', 'values',
            'team_title', 'team_description',
            'stats', 'status', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']
    
    def get_hero_image(self, obj):
        if obj.hero_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.hero_image.url)
            return obj.hero_image.url
        return None
    
    def get_mission_image(self, obj):
        if obj.mission_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.mission_image.url)
            return obj.mission_image.url
        return None
    
    def get_vision_image(self, obj):
        if obj.vision_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.vision_image.url)
            return obj.vision_image.url
        return None

class ContactInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactInfo
        fields = [
            'id', 'email', 'phone', 'address', 'office_hours', 'map_url',
            'linkedin_url', 'twitter_url', 'facebook_url', 'instagram_url',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

class SolutionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Solution
        fields = [
            'id', 'title', 'subtitle', 'description', 'icon', 'image', 
            'features', 'rank', 'status', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']
    
    def to_representation(self, instance):
        representation = super().to_representation(instance)
        if instance.image:
            request = self.context.get('request')
            if request:
                representation['image'] = request.build_absolute_uri(instance.image.url)
            else:
                representation['image'] = instance.image.url
        return representation

class FooterSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = FooterSettings
        fields = [
            'id', 'tagline', 'copyright_text', 'quick_links', 'legal_links',
            'newsletter_title', 'newsletter_description', 'status',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class PageBannerSerializer(serializers.ModelSerializer):
    class Meta:
        model = PageBanner
        fields = [
            'id', 'page', 'title', 'subtitle', 'image', 'status',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']
    
    def to_representation(self, instance):
        representation = super().to_representation(instance)
        if instance.image:
            request = self.context.get('request')
            if request:
                representation['image'] = request.build_absolute_uri(instance.image.url)
            else:
                representation['image'] = instance.image.url
        return representation
