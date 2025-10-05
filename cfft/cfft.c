#include "py/obj.h"
#include "py/runtime.h"
#include <math.h>
#include <complex.h>
#include <stdlib.h>

STATIC mp_obj_t cfft_fft(mp_obj_t input_list) {
    size_t len;
    mp_obj_t *items;
    mp_obj_get_array(input_list, &len, &items);

    double complex *x = malloc(sizeof(double complex) * len);
    for (size_t i = 0; i < len; i++) {
        double val = mp_obj_get_float(items[i]);
        x[i] = val + 0.0 * I;
    }

    if (len <= 1) {
        free(x);
        return input_list;
    }

    double complex *even = malloc(len/2 * sizeof(double complex));
    double complex *odd  = malloc(len/2 * sizeof(double complex));
    for (size_t i = 0; i < len/2; i++) {
        even[i] = x[i*2];
        odd[i]  = x[i*2+1];
    }

    for (size_t k = 0; k < len/2; k++) {
        double complex t = cexp(-2.0 * I * M_PI * k / len) * odd[k];
        x[k]       = even[k] + t;
        x[k+len/2] = even[k] - t;
    }

    mp_obj_list_t *out = MP_OBJ_TO_PTR(mp_obj_new_list(len, NULL));
    for (size_t i = 0; i < len; i++) {
        mp_obj_list_store(MP_OBJ_FROM_PTR(out), mp_obj_new_int(i),
                          mp_obj_new_float(creal(x[i])));
    }

    free(x);
    free(even);
    free(odd);
    return MP_OBJ_FROM_PTR(out);
}

STATIC MP_DEFINE_CONST_FUN_OBJ_1(cfft_fft_obj, cfft_fft);

STATIC const mp_rom_map_elem_t cfft_module_globals_table[] = {
    { MP_ROM_QSTR(MP_QSTR_fft), MP_ROM_PTR(&cfft_fft_obj) },
};

STATIC MP_DEFINE_CONST_DICT(cfft_module_globals, cfft_module_globals_table);

const mp_obj_module_t cfft_user_cmodule = {
    .base = { &mp_type_module },
    .globals = (mp_obj_dict_t*)&cfft_module_globals,
};

MP_REGISTER_MODULE(MP_QSTR_cfft, cfft_user_cmodule);
