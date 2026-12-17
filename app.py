import gradio as gr
from predictor import recommend_crop, predict_rainfall, CROPS

def crop_ui(N, P, K, temperature, humidity, ph, rainfall):
    return recommend_crop(N, P, K, temperature, humidity, ph, rainfall)

def rain_ui(crop, N, P, K, temperature, humidity, ph):
    return f"{predict_rainfall(crop, N, P, K, temperature, humidity, ph):.1f} mm"

crop_tab = gr.Interface(
    fn=crop_ui,
    inputs=[gr.Slider(0, 140, value=90, label="Nitrogen (N)"),
            gr.Slider(5, 145, value=42, label="Phosphorus (P)"),
            gr.Slider(5, 205, value=43, label="Potassium (K)"),
            gr.Slider(8, 44, value=21, label="Temperature (°C)"),
            gr.Slider(14, 100, value=82, label="Humidity (%)"),
            gr.Slider(3.5, 10, value=6.5, step=0.1, label="Soil pH"),
            gr.Slider(20, 300, value=203, label="Rainfall (mm)")],
    outputs=gr.Label(num_top_classes=5, label="Recommended crops"),
    description="Enter soil and climate values to get the most suitable crops.")

rain_tab = gr.Interface(
    fn=rain_ui,
    inputs=[gr.Dropdown(CROPS, value="rice", label="Crop"),
            gr.Slider(0, 140, value=90, label="Nitrogen (N)"),
            gr.Slider(5, 145, value=42, label="Phosphorus (P)"),
            gr.Slider(5, 205, value=43, label="Potassium (K)"),
            gr.Slider(8, 44, value=21, label="Temperature (°C)"),
            gr.Slider(14, 100, value=82, label="Humidity (%)"),
            gr.Slider(3.5, 10, value=6.5, step=0.1, label="Soil pH")],
    outputs=gr.Textbox(label="Estimated rainfall"),
    description="Estimate the rainfall typically associated with this crop and these conditions.")

demo = gr.TabbedInterface([crop_tab, rain_tab], ["Crop recommendation", "Rainfall estimate"],
                          title="Smart Crop Advisor")

if __name__ == "__main__":
    demo.launch()
