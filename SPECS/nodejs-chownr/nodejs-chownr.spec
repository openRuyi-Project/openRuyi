# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-chownr
Version:        3.0.0
Release:        %autorelease
Summary:        like `chown -R`
License:        BlueOak-1.0.0
URL:            https://github.com/isaacs/chownr
VCS:            git:https://github.com/isaacs/chownr.git
#!RemoteAsset:  sha256:b01b7b6a73e677b506af04cd24b8f7708d7161a4b31cb04e9eaa5931eeca52a9
Source0:        https://registry.npmjs.org/chownr/-/chownr-3.0.0.tgz
Provides:       npm(chownr) = 3.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
like `chown -R`

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/chownr/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/chownr/package.json

%files
%{_prefix}/lib/node_modules/chownr

%changelog
%autochangelog
