from pyscript import document

# List of photos with direct links
memories = [
    {
        "url": "https://plain-apac-prod-public.komododecks.com/202604/29/JEmXotxZznvAkUgrnpUU/image.png",
        "title": "CAT Graduation",
        "desc": "Proudly finishing our Citizen Advancement Training."
    },
    {
        "url": "https://plain-apac-prod-public.komododecks.com/202604/29/CVL1hCjRsvfDDGKJyCqc/image.png",
        "title": "SABAYANG PAGBIGKAS",
        "desc": "Our class performing Filipino poetry with spirit."
    },
    {
        "url": "https://plain-apac-prod-public.komododecks.com/202604/29/INyKhBoLbsEJYEXDUWQE/image.png",
        "title": "Christmas Party",
        "desc": "Holiday gift giving and fun times together."
    },
    {
        "url": "https://plain-apac-prod-public.komododecks.com/202605/05/9Eojoqt3PRMvHuv6zeSb/image.png",
        "title": "Our Achievers",
        "desc": "Celebrating the bright minds of our class."
    },
    {
        "url": "https://plain-apac-prod-public.komododecks.com/202604/29/J5nveX9LDI1aVGoS30Tt/image.png",
        "title": "Joint Campout",
        "desc": "Building teamwork and survival skills outdoors."
    },
    {
        "url": "https://plain-apac-prod-public.komododecks.com/202604/29/cLvLAwmvTP9fvmvVgqUp/image.jpg",
        "title": "Our class",
        "desc": "A group photo of the 10 Emerald family."
    }
]

# Get the HTML grid container
grid = document.getElementById("gallery-container")

for item in memories:
    # Build the HTML structure for each photo card
    card = document.createElement("div")
    card.className = "photo-card"
    # Added onclick to trigger the modal
    card.setAttribute("onclick", f"openModal('{item['url']}', '{item['desc']}')")
    
    photo_img = document.createElement("img")
    photo_img.src = item["url"]
    
    info_box = document.createElement("div")
    info_box.className = "photo-info"
    
    item_title = document.createElement("h3")
    item_title.innerText = item["title"]
    
    item_desc = document.createElement("p")
    item_desc.innerText = item["desc"]
    
    # Nest everything together
    info_box.appendChild(item_title)
    info_box.appendChild(item_desc)
    card.appendChild(photo_img)
    card.appendChild(info_box)
    
    # Append card to grid
    grid.appendChild(card)