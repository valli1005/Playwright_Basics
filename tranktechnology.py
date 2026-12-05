from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.tranktechnologies.com/#")
    print(page.title())
    page.wait_for_timeout(5000)

# Verticals  
    vr = page.locator('(//a[text()="Verticals"])[1]')

#Trading    
    tr = page.locator('//strong[text()="Trading"]')

#Stock Trading     
    Stocktr = page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-mobile-app-development-company"])[1]')
    
# Paper Trading 
    Papertr = page.locator('(//a[@href="https://www.tranktechnologies.com/paper-trading-app-development-company"])[1]')
    
#  CFD Trading
    CFDtr = page.locator('(//a[@href="https://www.tranktechnologies.com/cfd-trading-app-development-company"])[1]')
    
#  Trading App Development
    TradingAppDevtr = page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-development-in-massachusetts"])[1]')
    
#  Algo Trading
    Algotr = page.locator('(//a[@href="https://www.tranktechnologies.com/algo-trading-app-development-company"])[1]')
  
# custom-trading-software-development
    TradingSoftwareDevtr = page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
    
 #  Web Portal Trading
    WebPortaltr = page.locator('(//a[@href="https://www.tranktechnologies.com/webportal-trading-development"])[1]')

    trading_options = [Stocktr , Papertr, CFDtr, TradingAppDevtr, Algotr, TradingSoftwareDevtr, WebPortaltr]
    for i in trading_options:
        vr.hover()
        tr.hover()
        i.click()
        page.wait_for_load_state("load")
        page.go_back()



#  Retail and Ecommerce 
    RetailEcom = page.locator('//strong[text()="Retail and Ecommerce"]')

# eCommerce Website Development    
    EcomWebsiteDev = page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[2]')
   
# eCommerce App Development
    EcomAppDev = page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-app-development"])[1]')

    retailEcommerce_options = [EcomWebsiteDev, EcomAppDev]
    for i in retailEcommerce_options:
        vr.hover()
        RetailEcom.hover()
        i.click()
        page.wait_for_load_state("load")
        page.go_back()
    
# Health Care 
    Healthcare = page.locator('//strong[text()="Healthcare"]')

# Diet and Nutritions
    DietAndNutri = page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
    
#  Health tracking app
    HealthTrackingapp = page.locator('(//a[@href="https://www.tranktechnologies.com/health-tracking-app"])[1]')

    healthcare_options = [DietAndNutri, HealthTrackingapp]
    for i in healthcare_options:
        vr.hover()
        Healthcare.hover()
        i.click()
        page.wait_for_load_state("load")
        page.go_back()


# Fintech
    Fintech = page.locator('//strong[text()="Fintech"]')

#  POS      
    Pos = page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')

# Crypto Currency
    Crypto = page.locator('(//a[@href="https://www.tranktechnologies.com/cryptocurrency-mobile-app-development-company"])[1]')

    fintech_options = [Pos, Crypto]
    for i in fintech_options:
        vr.hover()
        Fintech.hover()
        i.click()
        page.wait_for_load_state("load")
        page.go_back()

# Custom Application
    CustomApp = page.locator('//strong[text()="Custom App"]')

# Desktop Application Development    
    DesktopAppDev = page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')

#HRM Development    
    HRMDev = page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]')
    
#Travel    
    Tarvel = page.locator('(//a[@href="https://www.tranktechnologies.com/travel-mobile-app-development-company"])[1]')
    
#Dating App Development    
    DatingAppDev = page.locator('(//a[@href="https://www.tranktechnologies.com/dating-app-development-company"])[1]')
    
#CRM Development USA
    CRMDevUSA = page.locator('(//a[@href="https://www.tranktechnologies.com/usa/custom-crm-development-company-usa"])[1]')
    
#CRM Development   
    CRMDev = page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]')
    
 #ERP App Development   
    ERPAppDev = page.locator('(//a[@href="https://www.tranktechnologies.com/erp-app-development-company"])[1]')

#E-Learning   
    ELearning = page.locator('(//a[@href="https://www.tranktechnologies.com/e-learning-mobile-app-development-company"])[1]')
    
#Real Estate   
    RealEstate = page.locator('(//a[@href="https://www.tranktechnologies.com/usa/custom-crm-development-company-usa"])[1]')

    customApp_options = [DesktopAppDev, HRMDev, Tarvel, DatingAppDev, CRMDevUSA, CRMDev, ERPAppDev, ELearning, RealEstate]
    for i in customApp_options:
        vr.hover()
        CustomApp.hover()
        i.click()
        page.wait_for_load_state("load")
        page.go_back()

#Technologies
    Technology = page.locator('(//a[text()="Technologies"])[1]')

#EcommerceDevelopment
    EcomDev = page.locator('//strong[text()="eCommerce Development"]')

#MangetoDevelopment
    MangetoDev = page.locator('(//a[@href="https://www.tranktechnologies.com/magento-development"])[1]')

#Codeigniter
    CodeigniterDev = page.locator('(//a[@href="https://www.tranktechnologies.com/codeigniter-development"])[1]')

#BigCommerce
    BigCommerce = page.locator('(//a[@href="https://www.tranktechnologies.com/big-commerce"])[1]')

#CS-Cart Development
    CSCartDev = page.locator('(//a[@href="https://www.tranktechnologies.com/cs-cart-development"])[1]')

#Nop Commerce
    NopCom = page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')

#LaravelDevelopment
    LaravelDev = page.locator('(//a[@href="https://www.tranktechnologies.com/laravel-development"])[1]')

#DrupalDevelopment
    DrupalDev = page.locator('(//a[@href="https://www.tranktechnologies.com/drupal-development"])[1]')

#JoomlaDevelopment
    JoomlaDev = page.locator('(//a[@href="https://www.tranktechnologies.com/joomla-development"])[1]')

#ExpressJSDevelopment
    ExpressJSDev = page.locator('(//a[@href="https://www.tranktechnologies.com/express-js-development"])[1]')

#OpenCartDevelopment
    OpenCartDev = page.locator('(//a[@href="https://www.tranktechnologies.com/opencart-development"])[1]')

#WordPressDevelopment
    WordPressDev = page.locator('(//a[@href="https://www.tranktechnologies.com/wordpress-development"])[1]')

#ShopifyDevelopment
    ShopifyDev = page.locator('(//a[@href="https://www.tranktechnologies.com/shopify-development"])[1]')

#NodeJSDevelopment
    NodeJSDev = page.locator('(//a[@href="https://www.tranktechnologies.com/node-js-development"])[1]')

#Woo Commerce
    WooCom = page.locator('(//a[@href="https://www.tranktechnologies.com/woocommerce-development"])[1]')

#Prestashop Development
    PrestashopDev = page.locator('(//a[@href="https://www.tranktechnologies.com/prestashop-development"])[1]')

#Wix Development
    WixDev = page.locator('(//a[@href="https://www.tranktechnologies.com/wix-development"])[1]')

#ReactJS Development
    ReactJSDev = page.locator('(//a[@href="https://www.tranktechnologies.com/react-js-development"])[1]')

    ecomdev_options = [MangetoDev, CodeigniterDev, BigCommerce, CSCartDev, NopCom, LaravelDev, DrupalDev, JoomlaDev, 
                       ExpressJSDev, OpenCartDev, WordPressDev, ShopifyDev, NodeJSDev, WooCom, PrestashopDev, WixDev, ReactJSDev]
    for i in ecomdev_options:
        Technology.hover()
        EcomDev.hover()
        i.click()
        page.wait_for_load_state("load")
        page.go_back()

#MobileAppDevelopment
    MobAppDev = page.locator('//strong[text()="Mobile App Development"]')

#ReactActiveMobAppDevelopment
    ReactActive = page.locator('(//a[@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')

#XamarinMobAppDevelopement
    Xamarin = page.locator('(//a[@href="https://www.tranktechnologies.com/xamarin-mobile-app-development"])[1]')

#FlutterMobAppDevelopment
    Flutter = page.locator('(//a[@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')

#SwiftMobAppDevelopment
    Swift = page.locator('(//a[@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')

#EnterpriseMobAppDevelopment
    Enterprise = page.locator('(//a[@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')

#KotlinMobAppDevelopment
    Kotlin = page.locator('(//a[@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')

#IonicMobAppDevelopment
    Ionic = page.locator('(//a[@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')

#AppointmentBookingDev
    AppointmentBooking = page.locator('(//a[@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')

    mobAppDev_options = [ReactActive, Xamarin, Flutter, Swift, Enterprise, Kotlin, Ionic, AppointmentBooking]
    for i in mobAppDev_options:
        Technology.hover()
        MobAppDev.hover()
        i.click()
        page.wait_for_load_state("load")
        page.go_back()

#Artificial Intelligence
    AI = page.locator('//strong[text()="Artificial Intelligence"]')
    Technology.hover()
    AI.click()
    page.wait_for_load_state("load")
    page.go_back()

#Blog
    Blog = page.locator('(//a[text()="Blog"])[1]')

#AppDevelopment
    AppDev = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/app-development/"])[2]')

#Artificial Intelligence
    ArtificialIntelligence = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/artificial-intelligence/"]')

#Content Making
    ContentMaking = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/content-marketing/"]')

#CRM Development
    CRMDevlp = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/crm-development/"]')

# Digital Marketing
    DigitalMarketing = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/digital-marketing/"]')

#Ecommerce Development
    EcommerceDev = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ecommerce-development/"])[5]')

#Email Marketing
    EmailMarketing = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/email-marketing/"]')

#Graphic Design
    GraphicDesign = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/graphic-design/"])[3]')

#SoftwareAndItCompany
    SoftwareAndItCom = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/software-it-company/"]')

#Software Development
    SoftwareDev = page.locator('//a[@href="https://www.tranktechnologies.com/blog/category/software-development/"]')

#UI UX Design
    UiUxDesign = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ui-ux-design/"])[5]')

#Web Development
    WebDev = page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/web-development/"])[5]')

    Category_options = [AppDev, ArtificialIntelligence, ContentMaking, CRMDevlp, DigitalMarketing, EcommerceDev, EmailMarketing, 
                        GraphicDesign, SoftwareAndItCom, SoftwareDev, UiUxDesign, WebDev]
    for i in Category_options:
        Blog.click()
        i.click()
        page.wait_for_load_state("load")
        page.go_back

#CMSWebsiteDev
    CMSWebsiteDev = page.locator('//a[@href="/cms-website-development-company-in-india"]')

#ecommerceDev
    EcommerceDev = page.locator('//a[@href="/ecommerce-web-development-company-in-india"]')

#CustomWebAppDev
    CustomWebAppDev = page.locator('//a[@href="/custom-web-portal-development-company-in-india"]')

#IOS App Dev
    IOSDev = page.locator('//a[@href="/ios-mobile-app-development-company-in-india"]')

#Android App Dev
    AndroidDev = page.locator('//a[@href="/android-mobile-app-development-company-in-india"]')

#Hybrid Mob App Dev
    HybridMobDev = page.locator('//a[@href="/hybrid-mobile-app-development-company-in-india"]')

#CrossPlatform App Dev
    CrossPlatformDev = page.locator('//a[@href="/cross-platform-mobile-app-development-company-in-india"]')

#Progressive Web App Dev
    ProgressiveWebAppDev = page.locator('//a[@href="/progressive-web-app-development-company-in-india"]')

#Logo Design
    Logods = page.locator('//a[@href="/logo-design-company-in-india"]')

#Banner Design
    Bannerds = page.locator('//a[@href="/banner-design-company-in-india"]')

#Packing Design
    Packingds = page.locator('//a[@href="/packaging-design-company-in-india"]')

#Business Cards
    Businessds = page.locator('//a[@href="/business-cards-design-company-in-india"]')

#MobileAppDesign
    MobileAppds = page.locator('//a[@href="/mobile-app-design-company-in-india"]')

#ResponsiveWebDesign
    ResponsiveWebds = page.locator('//a[@href="/responsive-web-design-company-in-india"]')

#Brand Identity Design
    BrandIdentityds = page.locator('//a[@href="/brand-identity-design-services-company-in-india"]')

#Download Portfolio
    DownloadPortfolio = page.locator('//a[@href="/assets/trank-profile.pdf"]')

    Link_options=[CMSWebsiteDev, EcommerceDev, CustomWebAppDev, IOSDev, AndroidDev, HybridMobDev, CrossPlatformDev, ProgressiveWebAppDev, 
                     Logods, Bannerds, Packingds, Businessds, MobileAppds, ResponsiveWebds, BrandIdentityds, DownloadPortfolio]
    for i in Link_options:
        i.click()
        page.wait_for_load_state("load")
        page.go_back()

#ContactUs
    ContactUs = page.locator('(//a[@href="https://www.tranktechnologies.com/contact-us"])[1]')

#Details
    Name = page.locator('(//input[@name="name"])[2]')
    Email = page.locator('(//input[@name="email"])[2]')
    SendOtp = page.locator('(//button[text()="Send OTP"])[2]')
    EnterOtp = page.locator('(//input[@name="otp"])[2]')
    Company = page.locator('(//input[@name="company"])[2]')
    Service = page.locator('(//select[@name="service"])[2]')
    Phone = page.locator('(//input[@name="phone"])[2]')
    Message = page.locator('(//textarea[@name="message"])[2]')

    ContactUs.click()
    Name.type("Valli")
    Email.type("valli1005v@gmail.com")
    SendOtp.click()
    page.once("dialog", lambda dialog: dialog.accept())
    EnterOtp.type("1111")
    Company.type("FIS")
    Service.select_option("Web Development")
    Phone.type("1234567890")
    Message.type("Course details required")
    page.wait_for_timeout(5000)


    WebAppDev = page.locator('//a[@href="https://www.tranktechnologies.com/web-development-company"]')
    
    CMSDev = page.locator('//a[@href="https://www.tranktechnologies.com/cms-website-development-company"]')

    EcomWebDev = page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[7]')

    CustomWebDev = page.locator('//a[@href="https://www.tranktechnologies.com/custom-web-portal-development-company"]')

    AppDevelopment = page.locator('(//a[@href="https://www.tranktechnologies.com/app-development-company"])[1]')

    IosAppDev = page.locator('//a[@href="https://www.tranktechnologies.com/ios-mobile-app-development-company"]')

    AndroidAppDev = page.locator('//a[@href="https://www.tranktechnologies.com/android-mobile-app-development-company"]')

    HybridMobAppDev = page.locator('//a[@href="https://www.tranktechnologies.com/hybrid-mobile-app-development-company"]')

    CrossPlatformAppDev = page.locator('//a[@href="https://www.tranktechnologies.com/cross-platform-mobile-app-development-company"]')

    ProgressiveAppDev = page.locator('//a[@href="https://www.tranktechnologies.com/progressive-web-app-development-company"]')

    GraphicDs = page.locator('//a[@href="https://www.tranktechnologies.com/graphic-design-company"]')

    LogoDesign = page.locator('//a[@href="https://www.tranktechnologies.com/logo-design-company"]')

    BannerDesign = page.locator('//a[@href="https://www.tranktechnologies.com/banner-design-company"]')

    PackingDesign = page.locator('//a[@href="https://www.tranktechnologies.com/packaging-design-company"]')

    BussinessCardDesign  = page.locator('//a[@href="https://www.tranktechnologies.com/business-cards-design-company"]')

    ContactUsLink_Options = [WebAppDev, CMSDev, EcomWebDev, CustomWebDev, AppDevelopment, IosAppDev, AndroidAppDev, HybridMobAppDev, 
                             CrossPlatformAppDev, ProgressiveAppDev, GraphicDs, LogoDesign, BannerDesign, PackingDesign,BussinessCardDesign]

    for i in ContactUsLink_Options:
        i.click()
        page.wait_for_load_state("load")
        page.go_back()


#Social Media Link
    Facebook = page.locator('//img[@alt="Facebook"]')
    LinkedIn = page.locator('//img[@alt="LinkedIn"]')
    Instagram = page.locator('(//img[@alt="Instagram"])[1]')
    Pinterest = page.locator('(//img[@alt="Instagram"])[2]')
    Twitter = page.locator('//img[@alt="Twitter"]')
    Youtube = page.locator('//img[@alt="Youtube"]')
    Quora = page.locator('//img[@alt="Quora"]')

    socialmedia_options = [Facebook, LinkedIn, Instagram, Pinterest, Twitter, Youtube, Quora]

#Portfolio
    Portfolio = page.locator('//a[@href="https://www.tranktechnologies.com/portfolio"]')
    ICSHomework = page.locator('//a[@href="https://www.icshomework.in/"]')
    WingsPharma = page.locator('//a[@href="https://www.wingspharma.com/"]')
    ArenaAnimation = page.locator('//a[@href="https://arenasonipat.com/"]')
    Home360 = page.locator('//a[@href="https://home360stores.com/"]')
    ClubMeetings = page.locator('(//a[text()="View More"])[5]')
    CordsCable = page.locator('//a[@href="https://cordscable.tranktechnologies.com/"]')
    PortfolioProject_options = [ICSHomework, WingsPharma, ArenaAnimation, Home360, ClubMeetings, CordsCable]

    for i in PortfolioProject_options:
        Portfolio.click()
        i.click()
        page.wait_for_load_state("load")
        page.go_back()

