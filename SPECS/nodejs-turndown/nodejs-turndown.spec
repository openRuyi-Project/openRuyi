# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-turndown
Version:        7.2.5
Release:        %autorelease
Summary:        A library that converts HTML to Markdown
License:        MIT
URL:            https://github.com/mixmark-io/turndown
VCS:            git:https://github.com/mixmark-io/turndown.git
#!RemoteAsset:  sha256:7252c4fc9410ca84f0c3b271fb5a3b412404db30f70b85d7d8f2c85f3c92b915
Source0:        https://registry.npmjs.org/turndown/-/turndown-7.2.5.tgz
Provides:       npm(turndown) = 7.2.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@mixmark-io/domino) = 2.3.0
Requires:       npm(@mixmark-io/domino) = 2.3.0

%description
A library that converts HTML to Markdown

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/turndown/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/turndown/package.json

%files
%{_prefix}/lib/node_modules/turndown

%changelog
%autochangelog
