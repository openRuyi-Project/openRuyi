# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-is-unicode-supported
Version:        2.1.0
Release:        %autorelease
Summary:        Detect whether the terminal supports Unicode
License:        MIT
URL:            sindresorhus/is-unicode-supported
VCS:            git:sindresorhus/is-unicode-supported.git
#!RemoteAsset:  sha256:77d5db0c1337a274a6068f66501ef05c87ca03c8d18c3ce3fc86ac58dab13752
Source0:        https://registry.npmjs.org/is-unicode-supported/-/is-unicode-supported-2.1.0.tgz
Provides:       npm(is-unicode-supported) = 2.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Detect whether the terminal supports Unicode

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/is-unicode-supported/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/is-unicode-supported/package.json

%files
%{_prefix}/lib/node_modules/is-unicode-supported

%changelog
%autochangelog
