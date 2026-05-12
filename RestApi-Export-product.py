import requests
import pandas as pd

# brand = fr"BC%20Racing"
# brand = fr"Mosselman"
brand = fr"MTS Technik"


def get_store_data(OUTPUT, API_VERSION, SHOP_NAME, API_KEY, PASSWORD):
    url = "https://%s:%s@%s.myshopify.com/admin/api/%s" % (API_KEY, PASSWORD, SHOP_NAME, API_VERSION)

    APIurl = url + fr"/products.json?selectedView=all&limit=250&vendor={brand}"
    # APIurl = url + fr"/products.json?selectedView=all&limit=250"

    print(APIurl)
    count = 0
    no_products = 250
    hasNext = True
    while hasNext:
        response = requests.get(APIurl)
        response1 = response.json()
        product_data = response1['products']
        finalData = []

        for product in product_data:
            product_title = product['title']
            variant_data = product['variants']
            vendor = product['vendor']
            handle = product['handle']
            types = product['product_type']
            tag = product['tags']
            suffix = product['template_suffix']
            body = product['body_html']
            status = product['status']
            options =product['options']

            for variant in variant_data:
                var_title = variant['title']
                product_id = variant['product_id']
                variant_id = variant['id']
                sku = variant['sku']
                barcode = variant['barcode']
                price_inc_VAT = variant['price']
                compare_at_price = variant['compare_at_price']
                variant_title = variant['title']
                weight = variant['grams']
                weight_unit = variant['weight_unit']
                inc_policy = variant['inventory_policy']
                
                option_names_values = {}

                for option in options:
                    name = option['name']
                    value = variant['option' + str(option['position'])]
                    option_names_values[name] = value

                    dict = {
                            'handle': handle,
                            'title': product_title,
                            
                            'vendor': vendor,
                            'variant title':var_title,
                            'variant_id': variant_id,
                            'product_id': product_id,
                            # 'desc': body,
                            'variant_sku': sku,
                            'inventory_policy': inc_policy,
                            'status': status,
                            'barcode': barcode,
                            'price_inc_VAT' : price_inc_VAT,
                            'compare_at_price': compare_at_price,
                            # 'option_name': name,
                            # 'option_value': values
                            # **option_names_values
                            'variant_weight': weight,
                            'tags': tag
                            }
                    finalData.append(dict)

        df = pd.DataFrame(finalData)
        df.to_csv(OUTPUT, mode='a', index=False, header=False)

        try:
            next_url = response.links['next']['url']

            APIurl = next_url.replace("https://%s.myshopify.com/admin/api/%s" % (SHOP_NAME, API_VERSION), url)

            count += 1
            no_products += 250
            print(f"Page {count}: {len(product_data)} products")

        except KeyError:
            hasNext = False

OUTPUT = fr"{brand}.csv"

# UK
get_store_data(OUTPUT, "######", "######", "######", "######")

