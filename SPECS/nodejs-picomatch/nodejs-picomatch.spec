# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-picomatch
Version:        4.0.7
Release:        %autorelease
Summary:        Blazing fast and accurate glob matcher written in JavaScript, with no dependencies and full support for standard and extended Bash glob features, including braces, extglobs, POSIX brackets, and regular expressions.
License:        MIT
URL:            micromatch/picomatch
VCS:            git:micromatch/picomatch.git
#!RemoteAsset:  sha256:ac3570dd8d8ffe25511ddbdaa153e3ee1f21f4517a0f16f206cda412db20026f
Source0:        https://registry.npmjs.org/picomatch/-/picomatch-4.0.7.tgz
Provides:       npm(picomatch) = 4.0.7
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Blazing fast and accurate glob matcher written in JavaScript, with no dependencies and full support for standard and extended Bash glob features, including braces, extglobs, POSIX brackets, and regular expressions.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/picomatch/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/picomatch/package.json

%files
%{_prefix}/lib/node_modules/picomatch

%changelog
%autochangelog
