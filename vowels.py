def main():
        
    letters = """Lorem ipsum odor amet, consectetuer adipiscing elit. Potenti sodales duis turpis curabitur dapibus etiam netus dignissim. Maecenas cubilia eget sit diam sollicitudin curabitur. Vulputate augue curabitur neque luctus dolor ornare eu felis litora. Litora per porta consectetur euismod senectus. Sollicitudin dolor aliquet urna massa diam facilisi ante fames. Placerat et facilisi in aenean maecenas. Lacinia etiam mus facilisis volutpat nisl fusce odio. Lacus a augue phasellus et placerat inceptos. Sociosqu primis nulla metus magnis suscipit imperdiet laoreet. Gravida dis ultrices ornare sociosqu ullamcorper dictum vivamus. Ridiculus sed semper at luctus, venenatis hendrerit malesuada nibh parturient. Mi sit ultrices penatibus placerat quis tincidunt semper fusce. Morbi rutrum aenean etiam; sodales libero netus semper magnis gravida! Vivamus ipsum semper himenaeos torquent eu euismod nec. Scelerisque rhoncus accumsan ridiculus ultrices lacinia ullamcorper hac. Litora convallis ad porta integer laoreet. Ahabitasse pretium enim nibh vulputate dui maximus. Fermentum lorem dis lacinia ligula phasellus metus non iaculis. Quisque tristique dignissim tortor mattis class pellentesque mus posuere? Eleifend nisi ultrices nam urna ultricies scelerisque. Ridiculus quisque rhoncus inceptos facilisi torquent sollicitudin. Nostra quam ad suscipit tempus nibh lobortis nisl litora. Aptent ac commodo sed quisque maecenas pharetra dignissim. Hac vel lobortis purus dolor phasellus bibendum dolor. Mi maximus nibh pharetra auctor ante quam gravida adipiscing consequat? Potenti conubia tempor consequat vitae dis elementum torquent. Fermentum aptent maximus vehicula; sodales bibendum erat commodo. Ultricies dolor viverra vestibulum cubilia adipiscing curae natoque magnis arcu. Massa convallis erat aliquam potenti hendrerit vestibulum. Neque aenean quam curabitur lacinia ac mauris lectus. Adipiscing facilisis ultrices donec dolor fusce commodo ante. Ultrices quis a; finibus aliquet iaculis etiam."""

    letters = letters.lower()

    vowels = "a", "e", "i", "o", "u"
    total = 0

    for text in letters:
        if text in vowels:
            total += 1

    print(total)

main()