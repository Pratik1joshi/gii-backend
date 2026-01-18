from django.core.management.base import BaseCommand
from myapp.models import (
    SiteSettings, NavigationSection, Navigation, UniqueSection,
    HomeStatistics, Faq, Gallery, Blog, HeroSection, AboutPage,
    ContactInfo, Solution, FooterSettings, PageBanner
)


class Command(BaseCommand):
    help = 'Populate database with sample data for all models'

    def handle(self, *args, **options):
        self.stdout.write('Starting to populate sample data...\n')

        # ============ SITE SETTINGS ============
        self.stdout.write('Creating Site Settings...')
        site_settings_data = [
            {
                'name': 'Site Logo',
                'key': 'site_logo',
                'title': 'Website Logo',
                'type': 'image',
                'text': None,
                'description': 'Main logo displayed in the header',
            },
            {
                'name': 'Site Name',
                'key': 'site_name',
                'title': 'Website Name',
                'type': 'text',
                'text': 'Golden Imperious Investment',
                'description': 'The main name of the website',
            },
            {
                'name': 'Tagline',
                'key': 'site_tagline',
                'title': 'Website Tagline',
                'type': 'text',
                'text': 'Building Wealth, Creating Legacy',
                'description': 'Company tagline',
            },
            {
                'name': 'Contact Email',
                'key': 'contact_email',
                'title': 'Contact Email',
                'type': 'text',
                'text': 'info@goldenimperious.com',
                'description': 'Main contact email address',
            },
            {
                'name': 'Contact Phone',
                'key': 'contact_phone',
                'title': 'Contact Phone',
                'type': 'text',
                'text': '+1 (555) 123-4567',
                'description': 'Main contact phone number',
            },
        ]
        for data in site_settings_data:
            SiteSettings.objects.update_or_create(key=data['key'], defaults=data)

        # ============ NAVIGATION SECTIONS ============
        self.stdout.write('Creating Navigation Sections...')
        navbar, _ = NavigationSection.objects.update_or_create(
            type='navbar',
            defaults={'name': 'Main Navigation', 'status': True}
        )
        footer_nav, _ = NavigationSection.objects.update_or_create(
            type='footer',
            defaults={'name': 'Footer Navigation', 'status': True}
        )

        # ============ NAVIGATION LINKS ============
        self.stdout.write('Creating Navigation Links...')
        nav_links = [
            {'section': navbar, 'name': 'Home', 'slug': '/', 'type': 'page', 'rank': 1},
            {'section': navbar, 'name': 'About', 'slug': '/about', 'type': 'page', 'rank': 2},
            {'section': navbar, 'name': 'Solutions', 'slug': '/solutions', 'type': 'page', 'rank': 3},
            {'section': navbar, 'name': 'Gallery', 'slug': '/gallery', 'type': 'page', 'rank': 4},
            {'section': navbar, 'name': 'Blog', 'slug': '/blog', 'type': 'page', 'rank': 5},
            {'section': navbar, 'name': 'FAQ', 'slug': '/faq', 'type': 'page', 'rank': 6},
            {'section': navbar, 'name': 'Contact', 'slug': '/contact', 'type': 'page', 'rank': 7},
        ]
        for link in nav_links:
            Navigation.objects.update_or_create(
                section=link['section'],
                name=link['name'],
                defaults=link
            )

        # ============ HERO SECTIONS ============
        self.stdout.write('Creating Hero Sections...')
        hero_data = [
            {
                'title': 'Invest in Your Future',
                'subtitle': 'Building Generational Wealth Through Strategic Investments',
                'description': 'Join thousands of investors who trust us with their financial future. Our proven track record spans over 47 years of excellence.',
                'button_text': 'Start Investing',
                'rank': 1,
                'status': True,
            },
            {
                'title': 'Premium Real Estate Opportunities',
                'subtitle': 'Exclusive Access to High-Value Properties',
                'description': 'Discover exceptional real estate investments with guaranteed returns. From luxury residential to commercial properties.',
                'button_text': 'View Properties',
                'rank': 2,
                'status': True,
            },
            {
                'title': 'Diversified Investment Portfolio',
                'subtitle': 'Minimize Risk, Maximize Returns',
                'description': 'Our expert team creates balanced portfolios tailored to your financial goals and risk tolerance.',
                'button_text': 'Learn More',
                'rank': 3,
                'status': True,
            },
        ]
        for data in hero_data:
            HeroSection.objects.update_or_create(title=data['title'], defaults=data)

        # ============ HOME STATISTICS ============
        self.stdout.write('Creating Home Statistics...')
        HomeStatistics.objects.update_or_create(
            id=1,
            defaults={
                'title': 'Key Statistics at a Glance',
                'stats': [
                    {'icon': 'Users', 'value': 251, 'suffix': '+', 'label': 'Loyal Investors'},
                    {'icon': 'Calendar', 'value': 47, 'suffix': '', 'label': 'Years of Legacy'},
                    {'icon': 'Layers', 'value': 7, 'suffix': '', 'label': 'Ventures'},
                    {'icon': 'Building2', 'value': 122, 'suffix': 'M+', 'label': 'Property Projects'},
                ],
                'features': [
                    'Competitive Returns',
                    'Asset Backend',
                    'Diversified Investments',
                ],
            }
        )

        # ============ FAQ ============
        self.stdout.write('Creating FAQ entries...')
        faq_data = [
            {
                'question': 'What is the minimum investment amount?',
                'answer': 'Our minimum investment starts at $10,000. This allows investors to participate in diversified portfolios while maintaining a manageable entry point. For larger investment opportunities, we offer tiered programs with enhanced benefits.',
                'rank': 1,
            },
            {
                'question': 'How are returns distributed to investors?',
                'answer': 'Returns are distributed quarterly through direct bank transfer or check. Investors receive detailed statements showing their portfolio performance, capital gains, and dividend distributions. Electronic statements are also available through our investor portal.',
                'rank': 2,
            },
            {
                'question': 'What types of properties do you invest in?',
                'answer': 'We invest in a diversified portfolio including commercial real estate, residential developments, industrial properties, and mixed-use projects. Our investment committee carefully evaluates each opportunity for risk-adjusted returns.',
                'rank': 3,
            },
            {
                'question': 'How can I track my investment performance?',
                'answer': 'All investors have access to our secure online portal where you can view real-time portfolio valuations, transaction history, and detailed performance reports. Our team also provides quarterly investment updates and annual comprehensive reviews.',
                'rank': 4,
            },
            {
                'question': 'What is your track record for returns?',
                'answer': 'Over our 47-year history, we have consistently delivered average annual returns of 12-18% to our investors. Our diversified approach and rigorous due diligence have helped us maintain steady performance even during market volatility.',
                'rank': 5,
            },
            {
                'question': 'Are there any fees associated with investing?',
                'answer': 'We charge a competitive management fee of 1.5% annually on assets under management. There are no hidden fees or performance penalties. Our fee structure is designed to align our interests with those of our investors.',
                'rank': 6,
            },
            {
                'question': 'How do I withdraw my investment?',
                'answer': 'Investments have a minimum holding period of 12 months. After this period, you can request a partial or full withdrawal with 30 days notice. Our team will guide you through the process and ensure a smooth transition.',
                'rank': 7,
            },
            {
                'question': 'Is my investment protected?',
                'answer': 'All investments are backed by tangible real estate assets. We maintain comprehensive insurance coverage and employ conservative leverage ratios. Our legal structure provides additional investor protections through LLC ownership.',
                'rank': 8,
            },
        ]
        for data in faq_data:
            Faq.objects.update_or_create(question=data['question'], defaults={**data, 'status': True})

        # ============ GALLERY ============
        self.stdout.write('Creating Gallery entries...')
        gallery_data = [
            {
                'title': 'Skyline Tower Development',
                'description': 'A 45-story mixed-use development featuring luxury condominiums and premium retail space in downtown financial district.',
                'rank': 1,
            },
            {
                'title': 'Oceanview Residences',
                'description': 'Exclusive beachfront residential community with 120 luxury homes featuring panoramic ocean views.',
                'rank': 2,
            },
            {
                'title': 'Commerce Park Business Center',
                'description': 'State-of-the-art commercial complex spanning 500,000 sq ft with sustainable building features.',
                'rank': 3,
            },
            {
                'title': 'Heritage Plaza Renovation',
                'description': 'Historic building restoration project transforming a 1920s landmark into modern office spaces.',
                'rank': 4,
            },
            {
                'title': 'Green Valley Estates',
                'description': 'Master-planned community with 350 single-family homes, parks, and community amenities.',
                'rank': 5,
            },
            {
                'title': 'Metro Industrial Park',
                'description': 'Prime industrial warehousing and distribution center near major transportation hubs.',
                'rank': 6,
            },
            {
                'title': 'Riverside Medical Complex',
                'description': 'Healthcare-focused development with medical offices, ambulatory care center, and pharmacy.',
                'rank': 7,
            },
            {
                'title': 'Urban Lofts Conversion',
                'description': 'Former manufacturing facility transformed into trendy residential lofts with modern amenities.',
                'rank': 8,
            },
        ]
        for data in gallery_data:
            Gallery.objects.update_or_create(title=data['title'], defaults={**data, 'status': True})

        # ============ SOLUTIONS ============
        self.stdout.write('Creating Solutions...')
        solutions_data = [
            {
                'title': 'Real Estate Investment',
                'subtitle': 'Premium Property Portfolios',
                'description': 'Invest in carefully selected real estate opportunities with proven appreciation potential. Our expert team identifies undervalued properties and development opportunities that deliver consistent returns.',
                'icon': 'Building2',
                'features': [
                    'Commercial Properties',
                    'Residential Developments',
                    'Industrial Real Estate',
                    'Mixed-Use Projects',
                ],
                'rank': 1,
            },
            {
                'title': 'Wealth Management',
                'subtitle': 'Comprehensive Financial Planning',
                'description': 'Our wealth management services help you grow and protect your assets through personalized investment strategies, tax optimization, and estate planning.',
                'icon': 'Briefcase',
                'features': [
                    'Portfolio Diversification',
                    'Risk Assessment',
                    'Tax Planning',
                    'Estate Planning',
                ],
                'rank': 2,
            },
            {
                'title': 'Private Equity',
                'subtitle': 'Exclusive Investment Opportunities',
                'description': 'Access private equity investments typically reserved for institutional investors. Participate in high-growth companies and special situations with significant upside potential.',
                'icon': 'TrendingUp',
                'features': [
                    'Growth Equity',
                    'Buyout Opportunities',
                    'Venture Capital',
                    'Special Situations',
                ],
                'rank': 3,
            },
            {
                'title': 'Fixed Income',
                'subtitle': 'Stable Returns, Lower Risk',
                'description': 'Build a foundation of stable income through our fixed income investment options. Ideal for investors seeking predictable returns with capital preservation.',
                'icon': 'Shield',
                'features': [
                    'Corporate Bonds',
                    'Secured Notes',
                    'Preferred Securities',
                    'Income Funds',
                ],
                'rank': 4,
            },
        ]
        for data in solutions_data:
            Solution.objects.update_or_create(title=data['title'], defaults={**data, 'status': True})

        # ============ BLOGS ============
        self.stdout.write('Creating Blog entries...')
        blogs_data = [
            {
                'title': '5 Key Strategies for Building Long-Term Wealth',
                'description': 'Discover proven strategies that successful investors use to build and preserve wealth across generations.',
                'content': '''
                    <h2>Introduction</h2>
                    <p>Building long-term wealth requires patience, discipline, and a well-thought-out strategy. In this article, we explore five key strategies that have helped our investors achieve their financial goals.</p>
                    
                    <h2>1. Start Early and Be Consistent</h2>
                    <p>The power of compound interest cannot be overstated. Starting your investment journey early, even with small amounts, can lead to significant wealth accumulation over time.</p>
                    
                    <h2>2. Diversify Your Portfolio</h2>
                    <p>Don't put all your eggs in one basket. A well-diversified portfolio spreads risk across different asset classes, sectors, and geographies.</p>
                    
                    <h2>3. Focus on Quality Investments</h2>
                    <p>Quality over quantity should be your mantra. Focus on investments with strong fundamentals and proven track records.</p>
                    
                    <h2>4. Stay Informed but Avoid Emotional Decisions</h2>
                    <p>Keep up with market trends but avoid making impulsive decisions based on short-term market movements.</p>
                    
                    <h2>5. Regular Portfolio Review</h2>
                    <p>Periodically review and rebalance your portfolio to ensure it aligns with your goals and risk tolerance.</p>
                ''',
                'read_time': 8,
                'rank': 1,
                'meta_title': '5 Wealth Building Strategies | Golden Imperious Investment',
                'meta_description': 'Learn the top 5 strategies for building long-term wealth from investment experts.',
            },
            {
                'title': 'The Future of Real Estate Investment in 2026',
                'description': 'Explore emerging trends and opportunities in the real estate market that savvy investors should watch.',
                'content': '''
                    <h2>Real Estate Market Overview</h2>
                    <p>The real estate market continues to evolve with new technologies, changing demographics, and shifting investor preferences.</p>
                    
                    <h2>Emerging Trends</h2>
                    <p>From sustainable buildings to smart homes, we analyze the trends shaping the future of real estate investment.</p>
                    
                    <h2>Technology in Real Estate</h2>
                    <p>PropTech innovations are transforming how we buy, sell, and manage properties.</p>
                    
                    <h2>Investment Opportunities</h2>
                    <p>Discover the sectors and regions that offer the most promising returns for real estate investors.</p>
                ''',
                'read_time': 6,
                'rank': 2,
                'meta_title': 'Real Estate Investment Trends 2026 | Golden Imperious',
                'meta_description': 'Discover the future of real estate investment and emerging opportunities in 2026.',
            },
            {
                'title': 'Understanding Risk vs. Reward in Investment',
                'description': 'A comprehensive guide to balancing risk and reward in your investment portfolio.',
                'content': '''
                    <h2>The Risk-Reward Relationship</h2>
                    <p>Every investment involves some level of risk, and understanding this relationship is crucial for making informed decisions.</p>
                    
                    <h2>Types of Investment Risk</h2>
                    <p>Market risk, credit risk, liquidity risk, and inflation risk are just a few types investors should understand.</p>
                    
                    <h2>Measuring Risk</h2>
                    <p>Learn about standard deviation, beta, and other metrics used to quantify investment risk.</p>
                    
                    <h2>Building a Balanced Portfolio</h2>
                    <p>Strategies for creating a portfolio that matches your risk tolerance and financial goals.</p>
                ''',
                'read_time': 10,
                'rank': 3,
                'meta_title': 'Risk vs Reward Guide | Golden Imperious Investment',
                'meta_description': 'Learn how to balance risk and reward in your investment portfolio with our comprehensive guide.',
            },
        ]
        for data in blogs_data:
            Blog.objects.update_or_create(title=data['title'], defaults={**data, 'status': True})

        # ============ ABOUT PAGE ============
        self.stdout.write('Creating About Page...')
        AboutPage.objects.update_or_create(
            id=1,
            defaults={
                'hero_title': 'About Golden Imperious Investment',
                'hero_subtitle': 'For over 47 years, we have been helping investors build wealth and secure their financial futures through strategic investment opportunities.',
                'mission_title': 'Our Mission',
                'mission_description': 'To empower individuals and families to achieve financial independence through access to premium investment opportunities, expert guidance, and transparent practices. We believe everyone deserves the chance to build generational wealth.',
                'vision_title': 'Our Vision',
                'vision_description': 'To be the most trusted investment partner for discerning investors worldwide, setting the standard for excellence, integrity, and innovation in wealth management.',
                'values_title': 'Our Core Values',
                'values': [
                    {
                        'icon': 'Shield',
                        'title': 'Integrity',
                        'description': 'We maintain the highest ethical standards in all our dealings, ensuring transparency and trust.',
                    },
                    {
                        'icon': 'Target',
                        'title': 'Excellence',
                        'description': 'We strive for excellence in everything we do, from investment selection to client service.',
                    },
                    {
                        'icon': 'Users',
                        'title': 'Partnership',
                        'description': 'We view our investors as partners and align our success with theirs.',
                    },
                    {
                        'icon': 'TrendingUp',
                        'title': 'Innovation',
                        'description': 'We continuously seek new opportunities and strategies to maximize investor returns.',
                    },
                ],
                'team_title': 'Our Leadership Team',
                'team_description': 'Our experienced leadership team brings decades of combined experience in finance, real estate, and investment management.',
                'stats': [
                    {'value': '47+', 'label': 'Years of Excellence'},
                    {'value': '$2.5B', 'label': 'Assets Under Management'},
                    {'value': '251+', 'label': 'Satisfied Investors'},
                    {'value': '15%', 'label': 'Average Annual Returns'},
                ],
                'status': True,
            }
        )

        # ============ CONTACT INFO ============
        self.stdout.write('Creating Contact Info...')
        ContactInfo.objects.update_or_create(
            id=1,
            defaults={
                'email': 'info@goldenimperious.com',
                'phone': '+1 (555) 123-4567',
                'address': '1234 Investment Boulevard, Suite 500\nNew York, NY 10001\nUnited States',
                'office_hours': 'Monday - Friday: 9:00 AM - 6:00 PM EST',
                'map_url': 'https://maps.google.com/?q=New+York,+NY',
                'linkedin_url': 'https://linkedin.com/company/golden-imperious',
                'twitter_url': 'https://twitter.com/goldenimperious',
                'facebook_url': 'https://facebook.com/goldenimperious',
                'instagram_url': 'https://instagram.com/goldenimperious',
            }
        )

        # ============ FOOTER SETTINGS ============
        self.stdout.write('Creating Footer Settings...')
        FooterSettings.objects.update_or_create(
            id=1,
            defaults={
                'tagline': 'Building Wealth, Creating Legacy',
                'copyright_text': '© 2026 Golden Imperious Investment. All rights reserved.',
                'quick_links': [
                    {'name': 'About Us', 'url': '/about'},
                    {'name': 'Solutions', 'url': '/solutions'},
                    {'name': 'Gallery', 'url': '/gallery'},
                    {'name': 'Contact', 'url': '/contact'},
                ],
                'legal_links': [
                    {'name': 'Privacy Policy', 'url': '/privacy-policy'},
                    {'name': 'Terms of Service', 'url': '/terms'},
                    {'name': 'Disclaimer', 'url': '/disclaimer'},
                ],
                'newsletter_title': 'Stay Informed',
                'newsletter_description': 'Subscribe to our newsletter for exclusive investment insights and opportunities.',
                'status': True,
            }
        )

        # ============ PAGE BANNERS ============
        self.stdout.write('Creating Page Banners...')
        banners_data = [
            {
                'page': 'about',
                'title': 'About Us',
                'subtitle': 'Discover our story, mission, and the team behind Golden Imperious Investment.',
            },
            {
                'page': 'contact',
                'title': 'Contact Us',
                'subtitle': 'Get in touch with our team. We\'re here to help you start your investment journey.',
            },
            {
                'page': 'solutions',
                'title': 'Our Solutions',
                'subtitle': 'Explore our comprehensive range of investment solutions tailored to your financial goals.',
            },
            {
                'page': 'gallery',
                'title': 'Project Gallery',
                'subtitle': 'View our portfolio of successful projects and developments across various sectors.',
            },
            {
                'page': 'faq',
                'title': 'Frequently Asked Questions',
                'subtitle': 'Find answers to common questions about our investment programs and processes.',
            },
            {
                'page': 'blog',
                'title': 'Insights & News',
                'subtitle': 'Stay updated with the latest investment trends, market insights, and company news.',
            },
        ]
        for data in banners_data:
            PageBanner.objects.update_or_create(page=data['page'], defaults={**data, 'status': True})

        # ============ UNIQUE SECTION ============
        self.stdout.write('Creating Unique Section...')
        UniqueSection.objects.update_or_create(
            id=1,
            defaults={
                'title': 'Experience the Golden Imperious Difference',
                'sub_title': 'Why Choose Us?',
                'description': 'With nearly five decades of experience, we have refined our approach to deliver exceptional results. Our commitment to transparency, expertise in market analysis, and personalized investment strategies set us apart from the competition.',
            }
        )

        self.stdout.write(self.style.SUCCESS('\n✅ Successfully populated all sample data!'))
        self.stdout.write(self.style.SUCCESS('You can now view the data in both admin panel and website.'))
