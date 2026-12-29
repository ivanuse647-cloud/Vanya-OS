Attribute VB_Name = "VanyaOSButtons"
Option Explicit

' Optional PowerPoint macros for buttons. These routines only navigate slides,
' update the demo clock, or change the demo accent; they do not run shell commands.

Private Sub Vanya_GoToSlide(ByVal slideNumber As Long)
    If slideNumber < 1 Or slideNumber > ActivePresentation.Slides.Count Then Exit Sub
    If SlideShowWindows.Count > 0 Then
        SlideShowWindows(1).View.GotoSlide slideNumber
    Else
        ActiveWindow.View.GotoSlide slideNumber
    End If
End Sub

Public Sub Vanya_ShowDesktop()
    Vanya_GoToSlide 1
End Sub

Public Sub Vanya_OpenStartMenu()
    Vanya_GoToSlide 2
End Sub

Public Sub Vanya_OpenExplorer()
    Vanya_GoToSlide 3
End Sub

Public Sub Vanya_OpenNotes()
    Vanya_GoToSlide 4
End Sub

Public Sub Vanya_OpenTerminal()
    Vanya_GoToSlide 5
End Sub

Public Sub Vanya_OpenCalculator()
    Vanya_GoToSlide 6
End Sub

Public Sub Vanya_OpenSettings()
    Vanya_GoToSlide 7
End Sub

Public Sub Vanya_UpdateClock()
    On Error GoTo MissingClock
    ActivePresentation.Slides(1).Shapes("Clock").TextFrame.TextRange.Text = _
        "Vanya  " & Format$(Now, "hh:mm")
    Exit Sub
MissingClock:
    MsgBox "На первом слайде не найдены часы.", vbInformation, "VANYA OS"
End Sub

Public Sub Vanya_ToggleAccent()
    On Error GoTo MissingAccent
    With ActivePresentation.Slides(1).Shapes("VanyaAccent").Fill.ForeColor
        If .RGB = RGB(82, 214, 190) Then
            .RGB = RGB(121, 164, 255)
        Else
            .RGB = RGB(82, 214, 190)
        End If
    End With
    Exit Sub
MissingAccent:
    MsgBox "Акцентный элемент не найден.", vbInformation, "VANYA OS"
End Sub
