# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-host-directory-picker-native
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Native-OS-chooser backend of the directory-picker seam for the DeepSeek Harness web GUI host
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:39cdd47b60f9e0957db3b8e6e974b3de51fdbab00ff7ee611bcc9de1f7f55ab0
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-host-directory-picker-native/-/dsh-host-directory-picker-native-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-host-directory-picker-native) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-host-directory-picker) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-native-command) = 0.3.0-rc.5
BuildRequires:  npm(koffi) = 3.1.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-host-directory-picker) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-native-command) = 0.3.0-rc.5
Requires:       npm(koffi) = 3.1.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Native-OS-chooser backend of the directory-picker seam for the DeepSeek Harness web GUI host

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-directory-picker-native/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-directory-picker-native/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-directory-picker-native

%changelog
%autochangelog
