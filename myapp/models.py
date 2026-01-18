from django.db import models

class SiteSettings(models.Model):
    TYPE_CHOICES = (
        ('text', 'Text'),
        ('description', 'Description'),
        ('image', 'Image'),
        ('url', 'URL'),
    )
    
    name = models.CharField(max_length=255)
    key = models.CharField(max_length=100, unique=True)
    title = models.CharField(max_length=255)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    text = models.TextField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    image = models.FileField(upload_to='site-settings/', null=True, blank=True)
    url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"
        
    def __str__(self):
        return f"{self.title} - {self.key}"
    
class NavigationSection(models.Model):
    SECTION_TYPES = (
        ('navbar', 'NavBar'),
        ('footer', 'Footer'),
    )
    name = models.CharField(max_length=50)
    type = models.CharField(max_length=20, choices=SECTION_TYPES, unique=True)
    status = models.BooleanField(default=True)
    
    def __str__(self):
        return self.type
    
class Navigation(models.Model):
    TYPE_CHOICES = (
        ('page', "Page"),
        ('link', 'Link'),
    )
    section = models.ForeignKey(NavigationSection, on_delete=models.CASCADE, related_name='links', null=True, blank=True)
    name = models.CharField(max_length=50)
    slug = models.SlugField(null=True, blank=True)
    url = models.URLField(null=True, blank=True)
    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    rank = models.PositiveIntegerField(default=1)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['rank']
    
    def __str__(self):
        return self.name
    
class UniqueSection(models.Model):
    title = models.TextField(unique=True, null=True, blank=True)
    sub_title = models.TextField(unique=True, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    image_1 = models.ImageField(upload_to='uniqueSection/', null=True, blank=True)
    image_2 = models.ImageField(upload_to='uniqueSection/', null=True, blank=True)
    
class HomeStatistics(models.Model):
    title = models.CharField(max_length=255, default="Key Statistics at a Glance")
    background_image = models.ImageField(upload_to='homeStatistics/', null=True, blank=True)
    stats = models.JSONField(default=list, help_text="List of statistics with icon, value, suffix, label")
    features = models.JSONField(default=list, help_text="List of feature strings")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
    
class Faq(models.Model):
    question = models.TextField(unique=True, null=True, blank=True)
    answer = models.TextField(null=True, blank=True)
    rank = models.PositiveBigIntegerField(default=1)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
class Gallery(models.Model):
    title = models.CharField(max_length=255, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='gallery/', null=True, blank=True)
    rank = models.PositiveIntegerField(default=1)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['rank']
    
    def __str__(self):
        return self.title or "Untitled Gallery Item"
    
class Blog(models.Model):
    title = models.TextField(unique=True, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    content = models.TextField(null=True, blank=True)
    rank = models.PositiveBigIntegerField(default=1)
    status = models.BooleanField(default=True)
    read_time = models.PositiveSmallIntegerField(null=True, blank=True, help_text="Reading time in minutes")
    meta_title = models.CharField(max_length=255, null=True, blank=True)
    meta_description = models.TextField(null=True, blank=True)
    meta_keywords = models.CharField(max_length=500, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
    
class Contact(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    subject = models.CharField(max_length=100)
    message = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    
    def __str__(self):
        return self.name

class HeroSection(models.Model):
    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='hero/', null=True, blank=True)
    button_text = models.CharField(max_length=100, blank=True, null=True)
    rank = models.PositiveIntegerField(default=1)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Hero Section"
        verbose_name_plural = "Hero Sections"
        ordering = ['rank']
    
    def __str__(self):
        return self.title

class AboutPage(models.Model):
    # Hero Section
    hero_title = models.CharField(max_length=255, default="About Us")
    hero_subtitle = models.TextField(blank=True, null=True)
    hero_image = models.ImageField(upload_to='about/', null=True, blank=True)
    
    # Mission Section
    mission_title = models.CharField(max_length=255, default="Our Mission")
    mission_description = models.TextField(blank=True, null=True)
    mission_image = models.ImageField(upload_to='about/', null=True, blank=True)
    
    # Vision Section
    vision_title = models.CharField(max_length=255, default="Our Vision")
    vision_description = models.TextField(blank=True, null=True)
    vision_image = models.ImageField(upload_to='about/', null=True, blank=True)
    
    # Values Section
    values_title = models.CharField(max_length=255, default="Our Values")
    values = models.JSONField(default=list, help_text="List of values with icon, title, description")
    
    # Team Section
    team_title = models.CharField(max_length=255, default="Our Team")
    team_description = models.TextField(blank=True, null=True)
    
    # Stats
    stats = models.JSONField(default=list, help_text="List of stats with value, label")
    
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "About Page"
        verbose_name_plural = "About Pages"
    
    def __str__(self):
        return f"About Page - {self.hero_title}"

class ContactInfo(models.Model):
    email = models.EmailField()
    phone = models.CharField(max_length=50)
    address = models.TextField()
    office_hours = models.CharField(max_length=255, blank=True, null=True)
    map_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    facebook_url = models.URLField(blank=True, null=True)
    instagram_url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Contact Information"
        verbose_name_plural = "Contact Information"

class Solution(models.Model):
    title = models.CharField(max_length=255)
    subtitle = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    icon = models.CharField(max_length=50, blank=True, null=True, help_text="Lucide icon name e.g. 'building', 'briefcase'")
    image = models.ImageField(upload_to='solutions/', null=True, blank=True)
    features = models.JSONField(default=list, help_text="List of feature strings")
    rank = models.PositiveIntegerField(default=1)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['rank']
    
    def __str__(self):
        return self.title

class FooterSettings(models.Model):
    # Branding
    tagline = models.CharField(max_length=255, default="Building Wealth, Creating Legacy")
    copyright_text = models.CharField(max_length=255, default="© 2026 Investo. All rights reserved.")
    
    # Quick Links (stored as JSON array)
    quick_links = models.JSONField(default=list, help_text="Array of {name, url}")
    
    # Legal Links
    legal_links = models.JSONField(default=list, help_text="Array of {name, url}")
    
    # Newsletter
    newsletter_title = models.CharField(max_length=100, default="Stay Informed")
    newsletter_description = models.TextField(default="Subscribe to our newsletter for exclusive insights.")
    
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Footer Settings"
        verbose_name_plural = "Footer Settings"
    
    def __str__(self):
        return "Footer Settings"
    
    def __str__(self):
        return f"Contact Info - {self.email}"


class PageBanner(models.Model):
    PAGE_CHOICES = (
        ('about', 'About'),
        ('contact', 'Contact'),
        ('solutions', 'Solutions'),
        ('gallery', 'Gallery'),
        ('faq', 'FAQ'),
        ('blog', 'Blog'),
    )
    
    page = models.CharField(max_length=50, choices=PAGE_CHOICES, unique=True)
    title = models.CharField(max_length=255)
    subtitle = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='page-banners/', null=True, blank=True)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Page Banner"
        verbose_name_plural = "Page Banners"
        ordering = ['page']
    
    def __str__(self):
        return f"{self.get_page_display()} Page Banner"

    