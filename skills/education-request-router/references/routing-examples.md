# Routing examples

| Request | Profile | Skills, in order |
|---|---|---|
| "Prepara mi sesión de Matemática para 4.º de primaria sobre fracciones" | `peru-cneb` | `curriculum-alignment`, `lesson-planning`, `formative-assessment`, `teaching-quality-assurance` |
| "Necesito una rúbrica para la exposición oral de 2.º de secundaria" | `peru-cneb` | `curriculum-alignment`, `assessment-rubrics`, `teaching-quality-assurance` |
| "Make a 20-question midterm for my university statistics course" | `generic` | `exam-and-item-writing`, `teaching-quality-assurance` |
| "Adapta esta ficha para un estudiante con baja visión" | `peru-cneb` | `accessible-materials-udl`, `teaching-quality-assurance` |
| "Slides for tomorrow's biology class on photosynthesis, 45 minutes" | `generic` | `lesson-planning`, `instructional-presentations`, `teaching-quality-assurance` |
| "Redacta las conclusiones descriptivas de mis estudiantes en nivel C" | `peru-cneb` | `curriculum-alignment`, `feedback-and-progress-reporting`, `teaching-quality-assurance` |
| "Planifica mi unidad de Ciencias Sociales de 3.º de secundaria" | `peru-cneb` | `curriculum-alignment`, `lesson-planning`, `assessment-rubrics`, `teaching-quality-assurance` |
| "Does this student have dyslexia? Here are his errors." | — | Router only: decline the diagnosis, offer `accessible-materials-udl` supports, refer to the school's specialists |

## Ambiguous requests

| Request | First question |
|---|---|
| "Hazme algo de fracciones" | "¿Para qué grado y qué necesitas: una sesión, una ficha, una evaluación o diapositivas?" |
| "Prepare my class" | "Which grade and subject, and how long is the class?" |

## Sources

- Biggs, J., & Tang, C. (2011). *Teaching for Quality Learning at University* (4th ed.). Open University Press. Constructive alignment.
- Ministerio de Educación del Perú (2016). *Currículo Nacional de la Educación Básica*, approved by RM N.° 281-2016-MINEDU.
