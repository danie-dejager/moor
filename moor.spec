Name:    moor
Summary: Simple UTF-8 pager with sensible defaults
Version: 2.20.0
Release: 1%{?dist}
License: BSD-2-Clause
URL:     https://github.com/walles/moor
Source0: https://github.com/walles/moor/archive/refs/tags/v%{version}.tar.gz

%define  debug_package %{nil}

BuildRequires: curl
BuildRequires: gcc
BuildRequires: make
BuildRequires: gzip
BuildRequires: golang
BuildRequires: git

%description
Moor is a pager for UTF-8 encoded text. It reads and displays
text from files or from pipelines. It is designed to work out of
the box with sensible defaults, without requiring user configuration.

%prep
%setup -q

%build
GO111MODULE=on go build -v -trimpath -modcacherw \
   -ldflags="-s -w -X main.versionString=%{version}" \
   -o %{name} ./cmd/%{name}

strip --strip-all %{name}
gzip %{name}.1

%install
mkdir -p %{buildroot}%{_bindir}
mkdir -p %{buildroot}%{_mandir}/man1
install -m 755 %{name} %{buildroot}%{_bindir}
install -m 644 %{name}.1.gz %{buildroot}%{_mandir}/man1

%files
%doc README.md
%license LICENSE
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1.gz

%changelog
* Sun Dec 20 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.20.0-1
* Thu Dec 17 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.19.10-1
- Theme styling for man pages
* Tue Dec 01 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.19.9-1
- Smoother sideways scrolling with mouse and trackpad
* Wed Nov 25 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.19.8-1
- Improve the reload experience
* Sun Nov 15 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.19.7-1
* Fri Oct 30 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.19.6-1
- Detect man pages by their title line
* Mon Oct 26 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.19.5-2
* Sat Oct 17 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.19.5-1
* Fri Oct 09 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.19.3-1
- Mouse support out of the box in more terminals
* Thu Sep 17 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.19.2-1
- Use terminal's own cursor in prompts
* Mon Sep 14 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.19.1-1
- Let filter share history with search
* Tue Sep 08 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.19.0-1
- Go requirement relaxed to 1.25
* Wed Aug 26 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.18.0-1
- Support embedding moor with your own screen
* Mon Aug 17 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.17.0-1
* Wed Aug 12 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.16.3-1
* Mon Aug 03 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.16.2-1
* Thu Jul 30 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.16.1-1
* Mon Jul 27 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.15.2-1
* Mon Jun 15 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.15.1-1
- Fix scrolling to end on initial search
* Fri Jun 12 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.15.0-1
- Accept +/pattern command line argument
* Tue Jun 09 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.14.0-1
* Tue Jun 02 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.13.4-1
- Fix crash on multiple files open.
* Thu May 28 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.13.3-1
* Fri May 11 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.13.2-1
- Fix crash
* Mon May 11 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.13.1-1
- Performance improvements for searching
* Sun May 10 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.13.0-1
- File reloading improvements
* Sun May 03 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.12.3-1
- Fix crash
* Thu Apr 30 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.12.2-1
* Thu Apr 16 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.12.1-1
* Wed Apr 15 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.12.0-1
* Sat Mar 07 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.11.1-1
* Wed Feb 25 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.11.0-1
* Sun Feb 22 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.10.5-1
- Handle paging non-seekable files
* Mon Feb 09 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.10.4-1
- Fix bug pressing "n" at the bottom of the input.
* Wed Jan 28 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.10.3-1
- Fix two crashes
* Mon Jan 19 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.10.2-1
* Fri Jan 02 2026 - Danie de Jager <danie.dejager@gmail.com> - 2.10.1-1
* Wed Dec 17 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.9.6-1
- Various improvements
* Tue Dec 09 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.9.5-1
- Fix non-working case insensitive search
* Sat Dec 06 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.9.4-1
* Sun Nov 30 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.9.3-1
- Search performance improvements
* Sat Nov 15 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.9.2-1
- 4x Speed improvement
* Sat Nov 15 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.9.1-1
* Fri Nov 14 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.9.0-1
- Add persistent search history
* Sun Nov 9 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.8.2-1
- Fix search hit line highlighting with word wrapping enabled.
- Show keyboard help while searching
- Inform user when toggling word wrapping
* Mon Nov 3 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.8.1-1
- searching could sometimes scroll right
- before this release, in Kitty and some other terminals, mouse selection didn't work while content was still loading. This should now be fixed.
- Add LESSSECURE=1 secure mode for systemctl
* Sun Oct 26 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.7.1-1
- Improve --terminal-fg with terminal bg images
- Use PAGER_LABEL env var to label stdin
* Sun Oct 19 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.6.1-1
- Support `#` in URLs 
- Add QuitIfOneScreen and NoLineNumbers to embed API
* Wed Oct 15 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.5.2-1
- Center search hits vertically
* Sun Oct 12 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.5.1-1
- Backwards searching now scrolls sideways as needed
* Tue Oct 7 2025 - Danie de Jager <danie.dejager@gmail.com> - 2.5.0-1
- Make forward search find sideways matches
* Fri Oct 3 2025 - Danie de Jager <danie.dejager@gmail.com>- 2.4.1-1
- Match less' behavior with piped stdin
* Mon Sep 29 2025 - Danie de Jager <danie.dejager@gmail.com>- 2.4.0-1
- Default tab size to 8 to be like less
* Thu Sep 25 2025 - Danie de Jager <danie.dejager@gmail.com>- 2.3.0-1
- Support opening multiple files
* Wed Sep 24 2025 - Danie de Jager <danie.dejager@gmail.com>- 2.2.1-1
- Provide line highlighting in more cases
* Sun Sep 21 2025 - Danie de Jager <danie.dejager@gmail.com>- 2.2.0-1
- Highlight lines with search hits
* Sat Sep 13 2025 - Danie de Jager <danie.dejager@gmail.com>- 2.1.1-1
- Working scroll + select in Windows Terminal
* Sun Aug 31 2025 - Danie de Jager <danie.dejager@gmail.com>- 2.1.0-1
- Accept `-` to mean "read from `stdin`"
* Tue Aug 26 2025 - Danie de Jager <danie.dejager@gmail.com>- 2.0.5-1
- Fixed a crash related to intermittent problem related to scrolling around the switch from line numbers 999 to 1000.
- Mac keyboards can now press option-arrow to scroll sideways one column at a time.
* Sat Aug 23 2025 - Danie de Jager <danie.dejager@gmail.com>- 2.0.4-2
- Update license
