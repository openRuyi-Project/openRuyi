# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-default-browser-id
Version:        5.0.1
Release:        %autorelease
Summary:        Get the bundle identifier of the default browser (macOS). Example: com.apple.Safari
License:        MIT
URL:            sindresorhus/default-browser-id
VCS:            git:sindresorhus/default-browser-id.git
#!RemoteAsset:  sha256:18589c23028f9bb44595dcf6693e8db73c33258237b59873b2ce34d5d6a80d19
Source0:        https://registry.npmjs.org/default-browser-id/-/default-browser-id-5.0.1.tgz
Provides:       npm(default-browser-id) = 5.0.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Get the bundle identifier of the default browser (macOS). Example: com.apple.Safari

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/default-browser-id/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/default-browser-id/package.json

%files
%{_prefix}/lib/node_modules/default-browser-id

%changelog
%autochangelog
