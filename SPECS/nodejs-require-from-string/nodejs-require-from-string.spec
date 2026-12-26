# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-require-from-string
Version:        2.0.2
Release:        %autorelease
Summary:        Require module from string
License:        MIT
URL:            floatdrop/require-from-string
VCS:            git:floatdrop/require-from-string.git
#!RemoteAsset:  sha256:8d5836fa586d719347738038dde324ccc126eb9d3b4b8dcff04a5b0915d7bc83
Source0:        https://registry.npmjs.org/require-from-string/-/require-from-string-2.0.2.tgz
Provides:       npm(require-from-string) = 2.0.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Require module from string

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/require-from-string/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/require-from-string/package.json

%files
%{_prefix}/lib/node_modules/require-from-string

%changelog
%autochangelog
