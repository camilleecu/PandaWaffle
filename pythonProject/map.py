from pynput.mouse import Controller, Listener
import folium
import pandas as pd
import pyperclip


data = pd.read_parquet("cardiac_cases_2ndcut.parquet.gzip", engine="pyarrow")
mouse = Controller()


def on_click(x, y, button, pressed):
    if pressed:
        az = pyperclip.paste()
        print(mouse.position, button, az)


def main():
    map2 = folium.Map(location=[50.866211367992285, 4.523620605468751], zoom_start=10, prefer_canvas=True)
    folium.features.ClickForLatLng(alert=False).add_to(map2)
    #folium.features.ClickForMarker().add_to(map2)
    for i in range(len(data["longitude_intervention_clean"])):
        if data["province_intervention"][i] in ["BRU", "VBR"]:
            folium.Circle([data["latitude_intervention_clean"][i], data["longitude_intervention_clean"][i]], radius=2, fill=True).add_to(map2)
    Listener(on_click=on_click).start()
    map2.show_in_browser()


main()
