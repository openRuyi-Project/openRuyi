# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-responsive
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Window media-query answers and mobile-device detection for every Web Client Slot component
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:ababa81817dc1415c7172468f59aae817de2662589bc7aefad7aca19bd4d7026
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-responsive/-/dsh-client-ui-responsive-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-responsive) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Window media-query answers and mobile-device detection for every Web Client Slot component

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-responsive/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-responsive/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-responsive

%changelog
%autochangelog
