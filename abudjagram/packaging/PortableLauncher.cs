// Abudjagram Desktop portable launcher. Licensed under GPL-3.0-or-later.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Globalization;
using System.IO;
using System.IO.Compression;
using System.Reflection;
using System.Security.Cryptography;
using System.Threading.Tasks;
using System.Windows.Forms;

[assembly: AssemblyTitle("Abudjagram Desktop Portable")]
[assembly: AssemblyProduct("Abudjagram Desktop")]
[assembly: AssemblyCompany("omigros")]
[assembly: AssemblyVersion("0.1.0.0")]
[assembly: AssemblyFileVersion("0.1.0.0")]

internal static class PortableLauncher
{
    private const string ArchiveResource = "Abudjagram.Bundle.zip";
    private static readonly bool Russian = CultureInfo.CurrentUICulture.TwoLetterISOLanguageName == "ru";

    [STAThread]
    private static int Main(string[] args)
    {
        // Packaging verification can extract and check files without opening the client.
        if (args.Length == 1 && args[0] == "--extract-only")
        {
            try { PrepareBundle(); return 0; }
            catch { return 1; }
        }

        Application.EnableVisualStyles();
        Application.SetCompatibleTextRenderingDefault(false);
        int exitCode = 0;
        using (var window = new Form())
        {
            window.Text = "Abudjagram Desktop";
            window.ClientSize = new System.Drawing.Size(400, 100);
            window.StartPosition = FormStartPosition.CenterScreen;
            window.FormBorderStyle = FormBorderStyle.FixedDialog;
            window.ControlBox = false;
            window.ShowInTaskbar = true;
            window.Controls.Add(new Label {
                Text = Russian ? "Подготовка Abudjagram…" : "Preparing Abudjagram…",
                AutoSize = true, Left = 18, Top = 18
            });
            window.Controls.Add(new ProgressBar {
                Style = ProgressBarStyle.Marquee, Left = 18, Top = 53, Width = 364, Height = 20
            });
            window.Shown += async delegate {
                try
                {
                    string directory = await Task.Run((Func<string>)PrepareBundle);
                    using (Process.Start(new ProcessStartInfo {
                        FileName = Path.Combine(directory, "Abudjagram.exe"),
                        WorkingDirectory = directory,
                        UseShellExecute = false
                    })) { }
                }
                catch (Exception exception)
                {
                    exitCode = 1;
                    MessageBox.Show(window, exception.Message, "Abudjagram Desktop",
                        MessageBoxButtons.OK, MessageBoxIcon.Error);
                }
                finally { window.Close(); }
            };
            Application.Run(window);
        }
        return exitCode;
    }

    private static string PrepareBundle()
    {
        string parent = Path.GetDirectoryName(Assembly.GetExecutingAssembly().Location);
        using (Stream stream = Assembly.GetExecutingAssembly().GetManifestResourceStream(ArchiveResource))
        using (var archive = new ZipArchive(stream, ZipArchiveMode.Read))
        {
            string root = ReadRoot(archive);
            string destination = Path.Combine(parent, root + "-portable");
            Dictionary<string, string> manifest = ReadManifest(archive, root);
            if (Directory.Exists(destination))
            {
                VerifyFiles(destination, manifest);
                return destination;
            }

            string staging = Path.Combine(parent, ".abudjagram-extract-" + Guid.NewGuid().ToString("N"));
            Directory.CreateDirectory(staging);
            try
            {
                foreach (ZipArchiveEntry entry in archive.Entries)
                {
                    string relative = entry.FullName.Substring(root.Length + 1);
                    if (relative.Length == 0) continue;
                    string path = SafePath(staging, relative);
                    if (entry.FullName.EndsWith("/", StringComparison.Ordinal))
                    {
                        Directory.CreateDirectory(path);
                    }
                    else
                    {
                        Directory.CreateDirectory(Path.GetDirectoryName(path));
                        entry.ExtractToFile(path, false);
                    }
                }
                VerifyFiles(staging, manifest);
                try { Directory.Move(staging, destination); }
                catch (IOException)
                {
                    // A second launcher may have completed extraction first.
                    if (!Directory.Exists(destination)) throw;
                    VerifyFiles(destination, manifest);
                }
                return destination;
            }
            finally
            {
                if (Directory.Exists(staging)) Directory.Delete(staging, true);
            }
        }
    }

    private static string ReadRoot(ZipArchive archive)
    {
        string root = null;
        foreach (ZipArchiveEntry entry in archive.Entries)
        {
            int slash = entry.FullName.IndexOf('/');
            if (slash <= 0) throw new InvalidDataException("Invalid portable archive layout.");
            string candidate = entry.FullName.Substring(0, slash);
            if (root == null) root = candidate;
            if (candidate != root || candidate == "." || candidate == ".." ||
                candidate.IndexOfAny(Path.GetInvalidFileNameChars()) >= 0)
                throw new InvalidDataException("Invalid portable archive layout.");
        }
        if (root == null) throw new InvalidDataException("The portable archive is empty.");
        return root;
    }

    private static Dictionary<string, string> ReadManifest(ZipArchive archive, string root)
    {
        ZipArchiveEntry entry = archive.GetEntry(root + "/SHA256SUMS.txt");
        if (entry == null) throw new InvalidDataException("Missing SHA256SUMS.txt.");
        var files = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        using (var reader = new StreamReader(entry.Open()))
        {
            string line;
            while ((line = reader.ReadLine()) != null)
            {
                if (String.IsNullOrWhiteSpace(line)) continue;
                if (line.Length < 67 || line.Substring(64, 2) != " *")
                    throw new InvalidDataException("Invalid SHA256SUMS.txt.");
                files.Add(line.Substring(66), line.Substring(0, 64));
            }
        }
        foreach (string required in new[] {"Abudjagram.exe", "python314.dll", "vcruntime140.dll"})
            if (!files.ContainsKey(required)) throw new InvalidDataException("Missing file: " + required);
        return files;
    }

    private static string SafePath(string directory, string relative)
    {
        string prefix = Path.GetFullPath(directory) + Path.DirectorySeparatorChar;
        string path = Path.GetFullPath(Path.Combine(directory, relative));
        if (!path.StartsWith(prefix, StringComparison.OrdinalIgnoreCase))
            throw new InvalidDataException("Invalid archive path: " + relative);
        return path;
    }

    private static void VerifyFiles(string directory, Dictionary<string, string> manifest)
    {
        if ((File.GetAttributes(directory) & FileAttributes.ReparsePoint) != 0)
            throw new IOException("The portable folder is a filesystem link: " + directory);
        using (var sha256 = SHA256.Create())
        {
            foreach (KeyValuePair<string, string> file in manifest)
            {
                string path = SafePath(directory, file.Key);
                if (!File.Exists(path) || (File.GetAttributes(path) & FileAttributes.ReparsePoint) != 0)
                    throw new IOException("Missing or invalid portable file: " + path);
                using (FileStream input = File.OpenRead(path))
                {
                    string digest = BitConverter.ToString(sha256.ComputeHash(input)).Replace("-", "");
                    if (!String.Equals(digest, file.Value, StringComparison.OrdinalIgnoreCase))
                        throw new IOException("File checksum mismatch: " + path);
                }
            }
        }
    }
}
