# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-fast-deep-equal
Version:        3.1.3
Release:        %autorelease
Summary:        Fast deep equal
License:        MIT
URL:            https://github.com/epoberezkin/fast-deep-equal
VCS:            git:https://github.com/epoberezkin/fast-deep-equal.git
#!RemoteAsset:  sha256:29dcb00bf8df8f2aa744fba6b4d18d173abd2a7a796dccf35a3041a0bd3f0c8f
Source0:        https://registry.npmjs.org/fast-deep-equal/-/fast-deep-equal-3.1.3.tgz
Provides:       npm(fast-deep-equal) = 3.1.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Fast deep equal

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/fast-deep-equal/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/fast-deep-equal/package.json

%files
%{_prefix}/lib/node_modules/fast-deep-equal

%changelog
%autochangelog
