# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-creation-recommendations
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Body of the personalized page card: location choice, creation progress, Undo and Restore
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:f6809c6b5005870e49f6ec349b6c7cf041978cc6b1a4438f1ecd4b1dbeee9148
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-creation-recommendations/-/dsh-client-ui-creation-recommendations-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-creation-recommendations) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Body of the personalized page card: location choice, creation progress, Undo and Restore

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-creation-recommendations/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-creation-recommendations/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-creation-recommendations

%changelog
%autochangelog
