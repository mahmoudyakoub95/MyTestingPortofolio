# XPath Task 1

1. Main `<h1>` element:
   `//h1[@id='mainTitle']`

2. Navigation link “About Us”:
   `//nav//a[@href='#about']`

3. Dropdown link “Graphic Design”:
   `//ul[@class='dropdown']//a[@href='#graphicdesign']`

4. Team member “Jane Smith”:
   `//div[@class='team']//h4[normalize-space()='Jane Smith']`

5. Description of “SEO Services”:
   `//div[@class='service-item'][h3[normalize-space()='SEO Services']]/p`

6. All service items in “Our Services”:
   `//section[@id='services']//div[@class='service-item']`

7. Email input field:
   `//form[@id='contactForm']//input[@type='email']`

8. Entire contact form:
   `//form[@id='contactForm']`

9. Footer paragraph:
   `//footer/p`

10. Name (`<h4>`) of the first team member:
    `//div[@class='team']//li[1]/h4`

11. Description of the second service item:
    `//section[@id='services']//div[@class='service-item'][2]/p`

12. “Contact Us” section heading:
    `//section[@id='contact']//h2`

13. All links inside the dropdown under “Services”:
    `//a[@href='#services']/following-sibling::ul[@class='dropdown']//a`

14. First `<li>` in “Our Team”:
    `//div[@class='team']//li[1]`

15. “Send Message” button:
    `//form[@id='contactForm']//input[@type='submit']`
