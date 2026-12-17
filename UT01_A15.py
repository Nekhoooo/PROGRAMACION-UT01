"""Porcentaje de aprobados por grupo"""
#Variables
estudiantes_matriculados_daw_d = 30
estudiantes_matriculados_daw_v = 28
estudiantes_matriculados_asir = 31
estudiantes_matriculados_total = estudiantes_matriculados_daw_d + estudiantes_matriculados_daw_v + estudiantes_matriculados_asir
estudiantes_aprobados_daw_d = 24
estudiantes_aprobados_daw_v = 19
estudiantes_aprobados_asir = 27
estudiantes_aprobados_total = estudiantes_aprobados_daw_d + estudiantes_aprobados_daw_v + estudiantes_aprobados_asir
porcentaje_aprobados_daw_d = (estudiantes_aprobados_daw_d / estudiantes_matriculados_daw_d) * 100
porcentaje_aprobados_daw_v = (estudiantes_aprobados_daw_v / estudiantes_matriculados_daw_v) * 100
porcentaje_aprobados_asir = (estudiantes_aprobados_asir / estudiantes_matriculados_asir) * 100
porcentaje_aprobados_total = (estudiantes_aprobados_total / estudiantes_matriculados_total) * 100


print(f"{'Grupos':<10}{'Matriculados':>14}{'Aprobados':>11}{'Porcentaje':>12}")
print("-" * 47)
print(f"{'1.º DAW D':<10}{estudiantes_matriculados_daw_d:>14}{estudiantes_aprobados_daw_d:>11}{porcentaje_aprobados_daw_d:>12.1f}".replace(".", ","))
print(f"{'1.º DAW D':<10}{estudiantes_matriculados_daw_v:>14}{estudiantes_aprobados_daw_v:>11}{porcentaje_aprobados_daw_v:>12.1f}".replace(".", ","))
print(f"{'1.º DAW D':<10}{estudiantes_matriculados_asir:>14}{estudiantes_aprobados_asir:>11}{porcentaje_aprobados_asir:>12.1f}".replace(".", ","))
print("-" * 47)
print(f"{'Total':<10}{estudiantes_matriculados_total:>14}{estudiantes_aprobados_total:>11}{porcentaje_aprobados_total:>12.1f}".replace(".", ","))
