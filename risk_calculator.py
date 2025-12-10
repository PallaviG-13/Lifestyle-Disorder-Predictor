class RiskCalculator:
    def __init__(self, user):
        self.user = user

    def calculate_risks(self):
        risks = {}

        # Anxiety
        anxiety_score = 0
        if self.user.stress_level >= 7: anxiety_score += 2
        if self.user.sleep < 6: anxiety_score += 1
        if self.user.screen_time > 8: anxiety_score += 1
        if self.user.social_interaction < 3: anxiety_score += 1
        risks['Anxiety'] = self.score_to_level(anxiety_score)

        # Depression
        depression_score = 0
        if self.user.exercise < 30: depression_score += 2
        if self.user.diet.lower() == 'unhealthy': depression_score += 1
        if self.user.stress_level >= 6: depression_score += 1
        if self.user.sleep < 6: depression_score += 1
        risks['Depression'] = self.score_to_level(depression_score)

        # Stress
        stress_score = 0
        if self.user.stress_level >= 6: stress_score += 2
        if self.user.exercise < 30: stress_score += 1
        if self.user.social_interaction < 3: stress_score += 1
        if self.user.screen_time > 8: stress_score += 1
        risks['Stress'] = self.score_to_level(stress_score)

        # Hypertension
        hyper_score = 0
        if self.user.age > 40: hyper_score += 1
        if self.user.stress_level >= 7: hyper_score += 1
        if self.user.sleep < 6: hyper_score += 1
        if self.user.smoking.lower() == 'yes' or self.user.alcohol.lower() == 'yes': hyper_score += 1
        if self.user.diet.lower() == 'unhealthy': hyper_score += 1
        risks['Hypertension'] = self.score_to_level(hyper_score)

        return risks

    def score_to_level(self, score):
        if score <= 1:
            return 'Low'
        elif score <= 3:
            return 'Medium'
        else:
            return 'High'
