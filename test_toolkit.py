from tpad_normalizer import likert, school_summary
def test_likert(): assert likert(21.5)==4.3
def test_summary(): assert school_summary([{'gender':'M','total':86,'observation_total':20,'lessons_taught':100}])['actual_lessons_taught']==100
