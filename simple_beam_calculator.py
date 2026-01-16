# Step 1: Import the library.
import FreeSimpleGUIQt as sg

# Step 2: Create the layout for the window.
# Step 7: Customize it.
text_length = sg.Text("Beam length", size=(12,0.6))
text_length_label = sg.Text("L =", size=(5,0.6), justification='r')
input_length = sg.Input(key="-L-", size=(12,0.6))
text_length_units = sg.Text("m", size=(4,0.6))

text_load = sg.Text("Uniform load", size=(12,0.6))
text_load_label = sg.Text("w =", size=(5,0.6), justification='r')
input_load = sg.Input(key="-W-", size=(12,0.6))
text_load_units = sg.Text("kN/m", size=(4,0.6))

text_support = sg.Text("Support at ends", size=(12,0.6))
text_support_fill = sg.Text("", size=(5,0.6))
combo_support = sg.Combo(["pinned", "fixed", "propped", "cantilever"], "pinned", size=(12,0.6), key="-SUPPORT-")
text_support_fill2 = sg.Text("", size=(4,0.6))

button_calculate = sg.Button("Calculate", size=(8, 1))
text_result = sg.Text("", key="-RESULTS-")

layout = [
    [text_length, text_length_label, input_length, text_length_units],
    [text_load, text_load_label, input_load, text_load_units],
    [text_support, text_support_fill, combo_support, text_support_fill2],
    [button_calculate, text_result]
]

# Step 3: Load the window.
window = sg.Window("Simple beam calculator", layout)

# Step 4: Continuously wait for user input.
while True :
    event, values = window.read()

    # Step 5: User presses the [X] button.
    if event == sg.WIN_CLOSED :
        break
    # Step 6: User presses [Calculate] instead.
    elif event == "-CALCULATE-" :
        try :
            L = float(values["-L-"])
            w = float(values["-W-"])
            support_type = values["-SUPPORT-"]
        except Exception as e :
            sg.popup_error("Wrong inputs.", title="Error")
            continue

        if support_type == "pinned" :
            M_p = w*L**2/8
            M_n = 0
        elif support_type == "fixed" :
            M_p = w*L**2/24
            M_n = w*L**2/12
        elif support_type == "propped" :
            M_p = 9*w*L**2/128
            M_n = w*L**2/8
        else :
            M_p = 0
            M_n = w*L**2/2

        window["-RESULTS-"].update(rf"M+_max = {round(M_p, 2)} kN-m, M-_max- = {round(M_n, 2)} kN-m")

# Step 5: Close the window.
window.close()