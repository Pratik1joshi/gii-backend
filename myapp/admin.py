from django.contrib import admin
from .models import *

# Register your models here.

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ('title', 'key', 'type', 'created_at')
    search_fields = ('title', 'key')
    list_filter = ('type',)

@admin.register(Navigation)
class NavigationAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'rank', 'status')
    list_filter = ('type', 'status')
    search_fields = ('name',)

@admin.register(NavigationSection)
class NavigationSectionAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'status')

@admin.register(HeroSection)
class HeroSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'rank', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('title',)

@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    list_display = ('hero_title', 'status', 'created_at')
    list_filter = ('status',)
    fieldsets = (
        ('Hero Section', {
            'fields': ('hero_title', 'hero_subtitle', 'hero_image')
        }),
        ('Mission', {
            'fields': ('mission_title', 'mission_description', 'mission_image')
        }),
        ('Vision', {
            'fields': ('vision_title', 'vision_description', 'vision_image')
        }),
        ('Values', {
            'fields': ('values_title', 'values')
        }),
        ('Team', {
            'fields': ('team_title', 'team_description')
        }),
        ('Statistics', {
            'fields': ('stats',)
        }),
        ('Settings', {
            'fields': ('status',)
        }),
    )

@admin.register(Faq)
class FaqAdmin(admin.ModelAdmin):
    list_display = ('question', 'rank', 'status')
    list_filter = ('status',)
    search_fields = ('question', 'answer')

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'subject')
    search_fields = ('name', 'email', 'subject')

@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ('email', 'phone', 'created_at')

@admin.register(HomeStatistics)
class HomeStatisticsAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')

@admin.register(UniqueSection)
class UniqueSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'sub_title')

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'rank', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('title', 'content')
