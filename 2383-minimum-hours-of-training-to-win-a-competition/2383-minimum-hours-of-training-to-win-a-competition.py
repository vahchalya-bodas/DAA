class Solution:
    def minNumberOfHours(self, initialEnergy, initialExperience, energy, experience):
        hours = 0

        # Energy
        total_energy = sum(energy)

        if initialEnergy <= total_energy:
            hours += total_energy + 1 - initialEnergy

        # Experience
        current_experience = initialExperience

        for exp in experience:
            if current_experience <= exp:
                needed = exp + 1 - current_experience
                hours += needed
                current_experience += needed

            current_experience += exp

        return hours