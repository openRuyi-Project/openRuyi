# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-joplin-turndown-plugin-gfm
Version:        1.0.73
Release:        %autorelease
Summary:        Turndown plugin to add GitHub Flavored Markdown extensions.
License:        MIT
URL:            https://github.com/laurent22/joplin
VCS:            git:https://github.com/laurent22/joplin.git
#!RemoteAsset:  sha256:49ca24e15160a5be32370d1f7fe91b4e78ad53a6b12f5c6f930b7633bb36c425
Source0:        https://registry.npmjs.org/@joplin/turndown-plugin-gfm/-/turndown-plugin-gfm-1.0.73.tgz
Provides:       npm(@joplin/turndown-plugin-gfm) = 1.0.73
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Turndown plugin to add GitHub Flavored Markdown extensions.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@joplin
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@joplin/turndown-plugin-gfm/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@joplin/turndown-plugin-gfm/package.json

%files
%{_prefix}/lib/node_modules/@joplin/turndown-plugin-gfm

%changelog
%autochangelog
