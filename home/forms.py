from django import forms


class VoteForm(forms.Form):
    choice = forms.TypedChoiceField(coerce=int, widget=forms.RadioSelect, label="Your vote")

    def __init__(self, poll, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["choice"].choices = poll.options
