import board
import busio

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.extensions.rgb import RGB, AnimationModes
from kmk.modules.encoder import EncoderHandler

keyboard = KMKKeyboard()
encoder_handler = EncoderHandler()

ROW0 = board.GP0
ROW1 = board.GP1
ROW2 = board.GP2
ROW3 = board.GP3
ROW4 = board.GP4
ROW5 = board.GP5
COL0 = board.GP6
COL1 = board.GP7
COL2 = board.GP8
COL3 = board.GP9
COL4 = board.GP10
COL5 = board.GP11
COL6 = board.GP12
COL7 = board.GP13
COL8 = board.GP14
COL9 = board.GP15
COL10 = board.GP16
COL11 = board.GP17
COL12 = board.GP18

LEDPIN = board.GP22

ENCODER1B = board.GP19
ENCODER1S1 = board.GP20
ENCODER1A = board.GP21

ENCODER2B = board.GP26
ENCODER2S1 = board.GP27
ENCODER2A = board.GP28

led = RGB(pixel_pin=LEDPIN, num_pixels=8, animation_mode=AnimationModes.BREATHING, animation_speed=0.2, brightness=20)


encoder_handler.pins = (
    (ENCODER1A, ENCODER1B, ENCODER1S1, False), 
    (ENCODER2A, ENCODER2B, ENCODER2S1, False), 
)

keyboard.modules.append(encoder_handler)
keyboard.extensions.append(led)
keyboard.col_pins = (COL0, COL1, COL2, COL3, COL4, COL5, COL6, COL7, COL8, COL9, COL10, COL11, COL12)
keyboard.row_pins = (ROW0, ROW1, ROW2, ROW3, ROW4, ROW5)
keyboard.diode_orientation = DiodeOrientation.COL2ROW

keyboard.encoder_map = [
    [
        (KC.VOLU, KC.VOLD, KC.MUTE),  
        (KC.BRIU, KC.BRID, KC.NO),   
    ]
]

keyboard.keymap = [

    [
        KC.ESC,  KC.F1,   KC.F2,   KC.F3,   KC.F4,   KC.F5,   KC.F6,   KC.F7,   KC.F8,   KC.F9,   KC.F10,  KC.F11,  KC.F12, 
        KC.GRV,  KC.N1,   KC.N2,   KC.N3,   KC.N4,   KC.N5,   KC.N6,   KC.N7,   KC.N8,   KC.N9,   KC.N0,   KC.MINS, KC.EQL,
        KC.TAB,  KC.Q,    KC.W,    KC.E,    KC.R,    KC.T,    KC.Y,    KC.U,    KC.I,    KC.O,    KC.P,    KC.LBRC, KC.RBRC,
        KC.CAPS, KC.A,    KC.S,    KC.D,    KC.F,    KC.G,    KC.H,    KC.J,    KC.K,    KC.L,    KC.SCLN, KC.QUOT, KC.BKSP,
        KC.LSFT, KC.Z,    KC.X,    KC.C,    KC.V,    KC.B,    KC.N,    KC.M,    KC.COMM, KC.DOT,  KC.SLSH, KC.RSFT, KC.BKSL,
        KC.LCTL, KC.LGUI, KC.LALT, KC.SPC,   KC.RALT,   KC.FN,  KC.RCTL,   KC.RGUI,   KC.NO, KC.NO, KC.NO, KC.NO, KC.ENT,
    ]
]

if __name__ == "__main__":
    keyboard.go()